from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from Crypto.Cipher import AES


def encrypt(payload, key, nonce, use_pyca):
    if use_pyca:
        return AESGCM(key).encrypt(nonce, payload, None)
    ciphertext, tag = AES.new(key, AES.MODE_GCM, nonce=nonce).encrypt_and_digest(payload)
    return ciphertext + tag
