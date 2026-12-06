from shared.sealing import seal


def seal_record(payload, key, nonce):
    return seal(payload, key, nonce)
