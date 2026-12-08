# 09 · Key-Value Store, Values Encrypted With a Password (Cloudflare tech screen, 2025-12)
# insert(key, value, password) stores the value encrypted with the password;
# get(key, password) returns the value, or None for a missing key or a wrong
# password; delete(key) removes the key. In the report searching was allowed; the
# candidate left hash and encrypt / decrypt as stubs, and with the interviewer's OK
# had an AI fill in SHA-256 and AES
#
# clarify:
# what is encrypted -> the value only; the key stays readable so lookup works
# wrong password -> None, same as a missing key
# insert on an existing key -> overwrites it, with the new password
# cipher -> AES-GCM from the `cryptography` package (pip install cryptography)
# wrong password -> GCM checks a tag, so decrypt fails: no password hash to store

import hashlib
import os

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


# 32-byte AES-256 key from the password (real code: a slow KDF such as scrypt)
def derive_key(password):
    return hashlib.sha256(password.encode()).digest()


# core idea: dict key -> (nonce, AES-GCM ciphertext); a wrong password fails the tag
# T: O(len(value)) per call, S: O(total bytes stored)
class SecureStore:
    def __init__(self):
        # records[key] = (nonce, encrypted value with its tag)
        self.records = {}

    def insert(self, key, value, password):
        # a fresh 12-byte nonce per insert; GCM must never reuse one with the same key
        nonce = os.urandom(12)
        cipher = AESGCM(derive_key(password)).encrypt(nonce, value.encode(), None)
        self.records[key] = (nonce, cipher)

    def get(self, key, password):
        if key not in self.records:
            return None
        nonce, cipher = self.records[key]
        try:
            plain = AESGCM(derive_key(password)).decrypt(nonce, cipher, None)
        except InvalidTag:
            return None
        return plain.decode()

    def delete(self, key):
        self.records.pop(key, None)


# ==================== follow-up 1 ====================
# change a password -> get with the old one, insert again with the new one

# False if the key is missing or the old password is wrong
def change_password(store, key, old_password, new_password):
    value = store.get(key, old_password)
    if value is None:
        return False
    store.insert(key, value, new_password)
    return True


def check(label, ok):
    print(label, "PASS" if ok else "FAIL")


def main():
    store = SecureStore()
    store.insert("token", "s3cret", "hunter2")
    check("round-trip", store.get("token", "hunter2") == "s3cret")
    check("wrong-password", store.get("token", "hunter3") is None)
    check("missing-key", store.get("nope", "hunter2") is None)
    check("not-plaintext-at-rest", b"s3cret" not in store.records["token"][1])

    store.insert("token", "rotated", "new-pass")
    check("overwrite-old-password-fails", store.get("token", "hunter2") is None)
    check("overwrite-new-password-works", store.get("token", "new-pass") == "rotated")

    store.insert("empty", "", "p")
    check("empty-value", store.get("empty", "p") == "")
    store.insert("long", "x" * 100, "p")
    check("long-value", store.get("long", "p") == "x" * 100)

    store.delete("token")
    check("deleted", store.get("token", "new-pass") is None)
    store.delete("token")
    check("delete-missing-is-quiet", store.get("long", "p") == "x" * 100)


main()
