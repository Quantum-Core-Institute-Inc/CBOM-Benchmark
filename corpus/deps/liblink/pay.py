"""Uses the cryptography library. The finding should link to the dependency."""
from cryptography.hazmat.primitives.asymmetric import rsa

def make_key():
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)
