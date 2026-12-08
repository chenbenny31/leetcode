"""
clarify:
    encrypted value only
    wrong password/missing key -> None
    insert on existing key -> overwrite
    cipher -> hashlib (sha256) for python
"""

import hashlib

def sha256(data):
    return hashlib.sha256(data).digest()

def encrypt(key, data):
    out = bytearray()
    block_num = 0
    when len(out) < len(data):
        block = sha256(key + block_num.to_bytes(8, "big"))
        for byte in block:
            if len(out) == len(data):
                break
            out.append(data[len(out)] ^ byte)
        block_num += 1
    return bytes(out)

def decrypt(key, data):
    return encrypt(key, data)

# cipher key is SHA256 of password
class SecureStore:
    def __init__(self):
        self.records = {}  # records[key][ = (hash-of-cipher-key, encrypted-val)

    def insert(self, key, value, password):
        secret = sha256(password.encode())
        self.records[key] = (sha256(secret), encrypt(secret, value.encode()))

    def get(self, key, password):
        if key not in self.records:
            return None
        check, cipher = self.records[key]
        secret = sha256(pass
