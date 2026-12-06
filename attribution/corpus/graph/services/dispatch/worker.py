from .providers import encrypt


def seal_record(payload, key, nonce, use_pyca):
    return encrypt(payload, key, nonce, use_pyca)
