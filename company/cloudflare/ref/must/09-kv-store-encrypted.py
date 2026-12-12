# 09 · Key-Value Store, Values Encrypted With a Password (Cloudflare tech screen, 2025-12)
# insert(key, value, password) stores the value encrypted with the password;
# get(key, password) returns the value, or None for a missing key or a wrong
# password; delete(key) removes the key. In the report the candidate wrote the store
# with hash and encrypt / decrypt as stubs, and with the interviewer's OK had them
# filled in with SHA-256 and AES
#
# clarify:
# what is encrypted -> the value only; the key stays readable so lookup works
# wrong password -> None, same as a missing key
# insert on an existing key -> overwrites it, with the new password
# cipher -> Python has SHA-256 (hashlib) but no AES: encrypt() is a stand-in; say
#           "in production this is a library's AES" and move on

import hashlib


def sha256(data):
    return hashlib.sha256(data).digest()


# stand-in for AES: XOR with SHA-256(key + block idx) blocks; the same call decrypts
def encrypt(key, data):
    out = bytearray()
    block_idx = 0
    while len(out) < len(data):
        block = sha256(key + block_idx.to_bytes(8, "big"))
        for byte in block:
            if len(out) == len(data):
                break
            out.append(data[len(out)] ^ byte)
        block_idx += 1
    return bytes(out)


def decrypt(key, data):
    return encrypt(key, data)


# core idea: the cipher key is SHA-256 of the password; a hash of that key is stored to
# check the password (storing the key itself would let anyone decrypt)
# T: O(len(value)) per call, S: O(total bytes stored)
class SecureStore:
    def __init__(self):
        # records[key] = (hash of the cipher key, encrypted value)
        self.records = {}

    def insert(self, key, value, password):
        secret = sha256(password.encode())
        self.records[key] = (sha256(secret), encrypt(secret, value.encode()))

    def get(self, key, password):
        if key not in self.records:
            return None
        check, cipher = self.records[key]
        secret = sha256(password.encode())
        if sha256(secret) != check:
            return None
        return decrypt(secret, cipher).decode()

    def delete(self, key):
        self.records.pop(key, None)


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
    check("value-longer-than-one-block", store.get("long", "p") == "x" * 100)

    store.delete("token")
    check("deleted", store.get("token", "new-pass") is None)
    store.delete("token")
    check("delete-missing-is-quiet", store.get("long", "p") == "x" * 100)


main()
