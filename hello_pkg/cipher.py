import codecs


def encode(text):
    reversed_text = text[::-1]
    return codecs.encode(reversed_text, "rot_13")


def decode(text):
    unrotated = codecs.decode(text, "rot_13")
    return unrotated[::-1]
