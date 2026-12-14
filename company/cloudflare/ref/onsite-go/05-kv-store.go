// 05 · Encrypted KV Store (Cloudflare phone screen, extended for Go pairing)
// Register users, then log in to put, get, delete and list their keys.
// Persist each salt, password verifier and sealed values. Key names stay public.
//
// clarify:
// client -> one active login per store instance, sequential calls
// failed login -> clear the previous session, registration never logs in
// namespace -> each user owns a separate key map, list keys in sorted order
// persistence -> in-memory records simulate disk, only the session holds a cipher

package main

import (
	"bytes"
	"crypto/aes"
	"crypto/cipher"
	"crypto/hmac"
	"crypto/pbkdf2"
	"crypto/rand"
	"crypto/sha256"
	"errors"
	"fmt"
	"sort"
)

var (
	errExists  = errors.New("user exists")
	errLogin   = errors.New("invalid login")
	errLocked  = errors.New("login required")
	errMissing = errors.New("key not found")
)

// Inject the password KDF and an authenticated cipher with automatic nonces.
type Derive func(password string, salt []byte) ([]byte, error)
type NewCipher func(key []byte) (cipher.AEAD, error)

func deriveKey(password string, salt []byte) ([]byte, error) {
	return pbkdf2.Key(sha256.New, password, salt, 600000, 32)
}

func newGCM(key []byte) (cipher.AEAD, error) {
	block, err := aes.NewCipher(key)
	if err != nil {
		return nil, err
	}
	// Go 1.24+ generates a fresh nonce and prefixes it to each sealed value.
	return cipher.NewGCMWithRandomNonce(block)
}

// Separate the stored verifier from the encryption key.
func derivePurpose(master []byte, purpose string) []byte {
	mac := hmac.New(sha256.New, master)
	mac.Write([]byte(purpose))
	return mac.Sum(nil)
}

type account struct {
	salt     []byte
	verifier []byte
	values   map[string][]byte
}

// core idea: derive once at login, bind each sealed value to its key name.
// T: one KDF per register / login, O(value bytes) put / get, O(n log n) list
// S: O(stored bytes + users), O(n) temporary space to list n names
type SecureStore struct {
	users     map[string]*account
	derive    Derive
	newCipher NewCipher
	active    *account
	box       cipher.AEAD
}

func NewSecureStore(derive Derive, newCipher NewCipher) *SecureStore {
	return &SecureStore{
		users:     make(map[string]*account),
		derive:    derive,
		newCipher: newCipher,
	}
}

func (s *SecureStore) Register(user, password string) error {
	if _, ok := s.users[user]; ok {
		return errExists
	}
	salt := make([]byte, 16)
	rand.Read(salt)
	master, err := s.derive(password, salt)
	if err != nil {
		return err
	}
	s.users[user] = &account{
		salt:     salt,
		verifier: derivePurpose(master, "verify"),
		values:   make(map[string][]byte),
	}
	return nil
}

func (s *SecureStore) Logout() {
	s.active = nil
	s.box = nil
}

func (s *SecureStore) Login(user, password string) error {
	s.Logout()
	acc, ok := s.users[user]
	if !ok {
		return errLogin
	}
	master, err := s.derive(password, acc.salt)
	if err != nil {
		return err
	}
	if !hmac.Equal(acc.verifier, derivePurpose(master, "verify")) {
		return errLogin
	}
	box, err := s.newCipher(derivePurpose(master, "values"))
	if err != nil {
		return err
	}
	if box.NonceSize() != 0 {
		return errors.New("cipher must manage its own nonces")
	}
	s.active = acc
	s.box = box
	return nil
}

func (s *SecureStore) Put(key, value string) error {
	if s.active == nil {
		return errLocked
	}
	s.active.values[key] = s.box.Seal(nil, nil, []byte(value), []byte(key))
	return nil
}

func (s *SecureStore) Get(key string) (string, error) {
	if s.active == nil {
		return "", errLocked
	}
	data, ok := s.active.values[key]
	if !ok {
		return "", errMissing
	}
	plain, err := s.box.Open(nil, nil, data, []byte(key))
	if err != nil {
		return "", err
	}
	return string(plain), nil
}

func (s *SecureStore) Delete(key string) error {
	if s.active == nil {
		return errLocked
	}
	if _, ok := s.active.values[key]; !ok {
		return errMissing
	}
	delete(s.active.values, key)
	return nil
}

func (s *SecureStore) List() ([]string, error) {
	if s.active == nil {
		return nil, errLocked
	}
	keys := make([]string, 0, len(s.active.values))
	for key := range s.active.values {
		keys = append(keys, key)
	}
	sort.Strings(keys)
	return keys, nil
}

func check(label string, ok bool) {
	if !ok {
		panic(label + " FAIL")
	}
	fmt.Println(label, "PASS")
}

func main() {
	s := NewSecureStore(deriveKey, newGCM)
	check("register", s.Register("sam", "demo") == nil)
	check("duplicate", s.Register("sam", "other") == errExists)
	check("locked", s.Put("x", "1") == errLocked)
	check("login", s.Login("sam", "demo") == nil)
	check("put", s.Put("x", "data") == nil)
	first := s.active.values["x"]
	check("rewrite", s.Put("x", "data") == nil)
	check("fresh-nonce", !bytes.Equal(first, s.active.values["x"]))
	check("empty", s.Put("a", "") == nil)
	keys, err := s.List()
	check("ordered", err == nil && len(keys) == 2 && keys[0] == "a" && keys[1] == "x")
	check("bad-password", s.Login("sam", "wrong") == errLogin)
	_, err = s.Get("x")
	check("session-cleared", err == errLocked)
	_, err = s.List()
	check("locked-list", err == errLocked)
	check("locked-delete", s.Delete("x") == errLocked)
	check("unknown-user", s.Login("lee", "demo") == errLogin)
	check("second-user", s.Register("lee", "demo") == nil)
	check("separate-salt", !bytes.Equal(s.users["lee"].salt, s.users["sam"].salt))
	check("switch", s.Login("lee", "demo") == nil)
	_, err = s.Get("x")
	check("isolated", err == errMissing)
	check("same-key", s.Put("x", "other") == nil)
	check("relogin", s.Login("sam", "demo") == nil)
	got, err := s.Get("x")
	check("round-trip", err == nil && got == "data")
	got, err = s.Get("a")
	check("empty-round-trip", err == nil && got == "")
	s.active.values["a"] = first
	_, err = s.Get("a")
	check("swapped-key", err != nil)
	s.active.values["x"][0] ^= 1
	_, err = s.Get("x")
	check("tampered", err != nil)
	check("delete", s.Delete("a") == nil)
	check("missing", s.Delete("a") == errMissing)
	keys, err = s.List()
	check("after-delete", err == nil && len(keys) == 1 && keys[0] == "x")
}

// follow-up:
// 1. concurrent clients -> separate sessions and lock each account's map
// 2. password rotation -> wrap a random data key and rewrap only that key
// 3. changing KDF settings -> persist algorithm and parameters per user
