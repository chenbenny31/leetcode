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
