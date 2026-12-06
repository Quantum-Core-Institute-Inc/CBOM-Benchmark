from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def encrypt(payload, key, nonce):
    return AESGCM(key).encrypt(nonce, payload, None)
