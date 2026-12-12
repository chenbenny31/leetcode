// 05 · Key-Value Store, Values Encrypted With a Password (Cloudflare tech screen 2025-12)
// Insert(key, value, password) stores the value encrypted; Get(key, password) returns
// it, or false for a missing key or a wrong password; Delete(key) removes the key.
// The report: what matters is how you store it; hash and encrypt were stubs at first
//
// clarify:
// what is encrypted -> the value only; the key stays readable for lookup
// wrong password -> not found, same as a missing key
// Insert on an existing key -> overwrites it, with the new password

package main

import (
	"crypto/sha256"
	"fmt"
	"strings"
)

// placeholders: real code would use crypto/aes with cipher.NewGCM, keyed from the password
func encrypt(value, password string) string {
	return "enc(" + value + ")"
}

func decrypt(cipher, password string) string {
	return strings.TrimSuffix(strings.TrimPrefix(cipher, "enc("), ")")
}

type record struct {
	// sha256 of the password, to check it on Get
	pwHash [32]byte
	cipher string
}

// core idea: never store the value or the password itself; per key store the password's
// hash and the encrypted value, and check the hash before decrypting
// T: O(len(value)) per call, S: O(total bytes stored)
type SecureStore struct {
	records map[string]record
}

func NewSecureStore() *SecureStore {
	return &SecureStore{records: map[string]record{}}
}

func (s *SecureStore) Insert(key, value, password string) {
	s.records[key] = record{sha256.Sum256([]byte(password)), encrypt(value, password)}
}

func (s *SecureStore) Get(key, password string) (string, bool) {
	rec, ok := s.records[key]
	if !ok || sha256.Sum256([]byte(password)) != rec.pwHash {
		return "", false
	}
	return decrypt(rec.cipher, password), true
}

func (s *SecureStore) Delete(key string) {
	delete(s.records, key)
}

func check(label string, ok bool) {
	if ok {
		fmt.Println(label, "PASS")
	} else {
		fmt.Println(label, "FAIL")
	}
}

func main() {
	s := NewSecureStore()
	s.Insert("token", "s3cret", "hunter2")
	got, ok := s.Get("token", "hunter2")
	check("round-trip", ok && got == "s3cret")
	_, ok = s.Get("token", "hunter3")
	check("wrong-password", !ok)
	_, ok = s.Get("nope", "hunter2")
	check("missing-key", !ok)
	check("not-plaintext", s.records["token"].cipher != "s3cret")

	s.Insert("token", "rotated", "new-pass")
	_, ok = s.Get("token", "hunter2")
	check("overwrite-old-password-fails", !ok)
	got, ok = s.Get("token", "new-pass")
	check("overwrite-new-password-works", ok && got == "rotated")

	s.Delete("token")
	_, ok = s.Get("token", "new-pass")
	check("deleted", !ok)
}
