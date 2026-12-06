"""Billing app. Findings here belong to billing, not auth."""
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

def make_key():
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)

def encrypt(key, iv, data):
    return Cipher(algorithms.AES(key), modes.CBC(iv)).encryptor()
