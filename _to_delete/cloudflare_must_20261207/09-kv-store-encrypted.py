# 09 · Key-Value Store, Values Encrypted at Rest (Cloudflare tech screen, 2025-12)
# put(key, value, password) stores the value encrypted with a key derived from the
# password; get(key, password) returns the value, or None for a missing key or a
# wrong password; delete(key) removes the key. Searching the docs was allowed
#
# clarify:
# what is encrypted -> the value only; the key stays readable so lookup works
# wrong password -> None, same as a missing key; never return garbage
# same key put again -> overwrites, with a new salt and possibly a new password
# cipher -> the report used AES; the standard library has none, so the stand-in here
#           is a SHA-256 keystream; production is AES-GCM from the cryptography package
# delete of a missing key -> no error

import hashlib
import hmac
import os
import threading

ROUNDS = 100000


# key for one record: slow hash of password + salt, so equal passwords give
# different keys and guessing a password is expensive
def derive_key(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ROUNDS)


# XOR with a keystream of SHA-256(secret + block idx) blocks; the same call decrypts
def xor_stream(secret, data):
    out = bytearray()
    block_idx = 0
    while len(out) < len(data):
        block = hashlib.sha256(secret + block_idx.to_bytes(8, "big")).digest()
        for byte in block:
            if len(out) == len(data):
                break
            out.append(data[len(out)] ^ byte)
        block_idx += 1
    return bytes(out)


# core idea: per record keep (salt, ciphertext, tag); the tag is an HMAC of the
# ciphertext under the derived key, so a wrong password fails the tag check
# T: put / get O(len(value)) plus one key derivation, S: O(total bytes stored)
class SecureStore:
    def __init__(self):
        # records[key] = (salt, ciphertext, tag)
        self.records = {}

    def put(self, key, value, password):
        salt = os.urandom(16)
        secret = derive_key(password, salt)
        cipher = xor_stream(secret, value.encode())
        tag = hmac.new(secret, cipher, hashlib.sha256).digest()
        self.records[key] = (salt, cipher, tag)

    def get(self, key, password):
        if key not in self.records:
            return None
        salt, cipher, tag = self.records[key]
        secret = derive_key(password, salt)
        want = hmac.new(secret, cipher, hashlib.sha256).digest()
        if not hmac.compare_digest(tag, want):
            return None
        return xor_stream(secret, cipher).decode()

    def delete(self, key):
        self.records.pop(key, None)


# ==================== follow-up 1 ====================
# real cipher -> AESGCM(key).encrypt(nonce, data, None); the GCM tag replaces the HMAC

# AES-GCM from the cryptography package (pip install cryptography) encrypts and tags
# in one call, so the HMAC goes away; imported inside so this file runs without it
class AesStore:
    def __init__(self):
        # records[key] = (salt, nonce, ciphertext with the GCM tag at its end)
        self.records = {}

    def put(self, key, value, password):
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
        salt = os.urandom(16)
        # 12 random bytes; a nonce must never repeat under the same key
        nonce = os.urandom(12)
        aes = AESGCM(derive_key(password, salt))
        # the key name as associated data: a record copied under another key fails
        cipher = aes.encrypt(nonce, value.encode(), key.encode())
        self.records[key] = (salt, nonce, cipher)

    def get(self, key, password):
        from cryptography.exceptions import InvalidTag
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
        if key not in self.records:
            return None
        salt, nonce, cipher = self.records[key]
        aes = AESGCM(derive_key(password, salt))
        try:
            return aes.decrypt(nonce, cipher, key.encode()).decode()
        except InvalidTag:
            return None


# ==================== follow-up 2 ====================
# one key for cipher and tag -> derive 64 bytes, first half encrypts, second half tags

# 64 bytes from one derivation: the first half encrypts, the second half tags
def derive_two_keys(password, salt):
    both = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ROUNDS, dklen=64)
    return both[:32], both[32:]


class SplitKeyStore(SecureStore):
    def put(self, key, value, password):
        salt = os.urandom(16)
        enc_key, mac_key = derive_two_keys(password, salt)
        cipher = xor_stream(enc_key, value.encode())
        tag = hmac.new(mac_key, cipher, hashlib.sha256).digest()
        self.records[key] = (salt, cipher, tag)

    def get(self, key, password):
        if key not in self.records:
            return None
        salt, cipher, tag = self.records[key]
        enc_key, mac_key = derive_two_keys(password, salt)
        want = hmac.new(mac_key, cipher, hashlib.sha256).digest()
        if not hmac.compare_digest(tag, want):
            return None
        return xor_stream(enc_key, cipher).decode()


# ==================== follow-up 3 ====================
# change a password -> get with the old one, put with the new one; needs the old one

# the store never keeps the plaintext, so only someone with the old password can do it
def change_password(store, key, old, new):
    value = store.get(key, old)
    if value is None:
        return False
    store.put(key, value, new)
    return True


# ==================== follow-up 4 ====================
# one master password -> random data key per record, wrapped by the master key

# envelope encryption: each record has its own random data key; the master key only
# encrypts ("wraps") those small keys. A new master password re-wraps the keys and
# never touches the values
class EnvelopeStore:
    def __init__(self, master_password):
        # one slow derivation here; each record then costs only fast hashes
        self.master = derive_key(master_password, os.urandom(16))
        # records[key] = (nonce, wrapped data key, ciphertext, tag)
        self.records = {}

    def put(self, key, value):
        data_key = os.urandom(32)
        # the nonce makes every wrap use a different keystream
        nonce = os.urandom(16)
        wrapped = xor_stream(self.master + nonce, data_key)
        cipher = xor_stream(data_key, value.encode())
        tag = hmac.new(data_key, cipher, hashlib.sha256).digest()
        self.records[key] = (nonce, wrapped, cipher, tag)

    def get(self, key):
        if key not in self.records:
            return None
        nonce, wrapped, cipher, tag = self.records[key]
        data_key = xor_stream(self.master + nonce, wrapped)
        want = hmac.new(data_key, cipher, hashlib.sha256).digest()
        if not hmac.compare_digest(tag, want):
            return None
        return xor_stream(data_key, cipher).decode()

    # T: O(records) small re-wraps; the ciphertexts stay as they are
    def rotate(self, new_password):
        master = derive_key(new_password, os.urandom(16))
        for key in self.records:
            nonce, wrapped, cipher, tag = self.records[key]
            data_key = xor_stream(self.master + nonce, wrapped)
            new_nonce = os.urandom(16)
            rewrapped = xor_stream(master + new_nonce, data_key)
            self.records[key] = (new_nonce, rewrapped, cipher, tag)
        self.master = master


# ==================== follow-up 5 ====================
# persistence -> append (key, salt, cipher, tag) to a log file; replay it on start

# every change is appended to a log file; on start the log is replayed in order.
# Keys may not hold a tab or a newline
class LoggedStore(SecureStore):
    def __init__(self, path):
        super().__init__()
        self.path = path
        if os.path.exists(path):
            self.replay()

    def replay(self):
        with open(self.path) as f:
            for line in f:
                # tab-separated, so an empty ciphertext stays an empty field
                fields = line.rstrip("\n").split("\t")
                if fields[0] == "put":
                    salt = bytes.fromhex(fields[2])
                    cipher = bytes.fromhex(fields[3])
                    tag = bytes.fromhex(fields[4])
                    self.records[fields[1]] = (salt, cipher, tag)
                else:
                    self.records.pop(fields[1], None)

    def append(self, fields):
        with open(self.path, "a") as f:
            f.write("\t".join(fields) + "\n")
            # on disk before put / delete returns
            f.flush()
            os.fsync(f.fileno())

    def put(self, key, value, password):
        super().put(key, value, password)
        salt, cipher, tag = self.records[key]
        self.append(["put", key, salt.hex(), cipher.hex(), tag.hex()])

    def delete(self, key):
        super().delete(key)
        self.append(["del", key])


# ==================== follow-up 6 ====================
# thread-safe -> one lock around the dict; derive the key outside the lock

# the lock covers only the dict; key derivation (slow on purpose) runs outside it
class ThreadSafeStore(SecureStore):
    def __init__(self):
        super().__init__()
        self.lock = threading.Lock()

    def put(self, key, value, password):
        salt = os.urandom(16)
        secret = derive_key(password, salt)
        cipher = xor_stream(secret, value.encode())
        tag = hmac.new(secret, cipher, hashlib.sha256).digest()
        with self.lock:
            self.records[key] = (salt, cipher, tag)

    def get(self, key, password):
        with self.lock:
            record = self.records.get(key)
        if record is None:
            return None
        salt, cipher, tag = record
        secret = derive_key(password, salt)
        want = hmac.new(secret, cipher, hashlib.sha256).digest()
        if not hmac.compare_digest(tag, want):
            return None
        return xor_stream(secret, cipher).decode()

    def delete(self, key):
        with self.lock:
            self.records.pop(key, None)


# ==================== follow-up 7 ====================
# user login -> users[name] = (salt, pbkdf2 of the password); compare_digest on login

class UserTable:
    def __init__(self):
        # users[name] = (salt, slow hash of the password); the password is never kept
        self.users = {}

    def register(self, name, password):
        if name in self.users:
            return False
        salt = os.urandom(16)
        self.users[name] = (salt, derive_key(password, salt))
        return True

    def login(self, name, password):
        if name not in self.users:
            return False
        salt, stored = self.users[name]
        # constant time: how long it takes does not tell how many bytes matched
        return hmac.compare_digest(stored, derive_key(password, salt))


# ==================== tests ====================


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    store = SecureStore()
    store.put("token", "s3cret", "hunter2")
    check("round-trip", store.get("token", "hunter2") == "s3cret")
    check("wrong-password", store.get("token", "hunter3") is None)
    check("missing-key", store.get("nope", "hunter2") is None)
    check("not-plaintext-at-rest", b"s3cret" not in store.records["token"][1])

    store.put("copy", "s3cret", "hunter2")
    same = store.records["copy"][1] == store.records["token"][1]
    check("same-value-different-ciphertext", not same)

    store.put("token", "rotated", "new-pass")
    check("overwrite-old-password-fails", store.get("token", "hunter2") is None)
    check("overwrite-new-password-works", store.get("token", "new-pass") == "rotated")

    store.put("empty", "", "p")
    check("empty-value", store.get("empty", "p") == "")
    store.put("long", "x" * 100, "p")
    check("value-longer-than-one-block", store.get("long", "p") == "x" * 100)

    store.delete("token")
    check("deleted", store.get("token", "new-pass") is None)
    store.delete("token")
    check("delete-missing-is-quiet", store.get("copy", "hunter2") == "s3cret")


main()

# follow-up:
# 1. real cipher -> AESGCM(key).encrypt(nonce, data, None); the GCM tag replaces the HMAC
# 2. one key for cipher and tag -> derive 64 bytes, first half encrypts, second half tags
# 3. change a password -> get with the old one, put with the new one; needs the old one
# 4. one master password -> random data key per record, wrapped by the master key
# 5. persistence -> append (key, salt, cipher, tag) to a log file; replay it on start
# 6. thread-safe -> one lock around the dict; derive the key outside the lock
# 7. user login -> users[name] = (salt, pbkdf2 of the password); compare_digest on login
