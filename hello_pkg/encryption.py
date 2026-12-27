import hashlib
import hmac
import os

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric.x25519 import (
    X25519PrivateKey,
    X25519PublicKey,
)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from dilithium_py.ml_dsa import ML_DSA_65
from kyber_py.ml_kem import ML_KEM_768


def derive_key(secret, info):
    return HKDF(
        algorithm=hashes.SHA256(), length=32, salt=None, info=info
    ).derive(secret)


def aes_256_gcm_round_trip(text):
    password_key = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=os.urandom(16),
        iterations=600000,
    ).derive(b"most-complex-hello-world")
    cipher = AESGCM(password_key)
    nonce = os.urandom(12)
    ciphertext = cipher.encrypt(nonce, text.encode(), b"aes-256-gcm stage")
    plaintext = cipher.decrypt(nonce, ciphertext, b"aes-256-gcm stage")
    return ciphertext.hex(), plaintext.decode()


def chacha20_poly1305_round_trip(text):
    cipher = ChaCha20Poly1305(os.urandom(32))
    nonce = os.urandom(12)
    ciphertext = cipher.encrypt(nonce, text.encode(), b"chacha20-poly1305 stage")
    plaintext = cipher.decrypt(nonce, ciphertext, b"chacha20-poly1305 stage")
    return ciphertext.hex(), plaintext.decode()


def ml_kem_round_trip(text):
    encapsulation_key, decapsulation_key = ML_KEM_768.keygen()
    shared_secret, encapsulation = ML_KEM_768.encaps(encapsulation_key)
    cipher = AESGCM(derive_key(shared_secret, b"ml-kem-768 hybrid"))
    nonce = os.urandom(12)
    ciphertext = cipher.encrypt(nonce, text.encode(), b"ml-kem stage")
    recovered_secret = ML_KEM_768.decaps(decapsulation_key, encapsulation)
    recovered_cipher = AESGCM(derive_key(recovered_secret, b"ml-kem-768 hybrid"))
    plaintext = recovered_cipher.decrypt(nonce, ciphertext, b"ml-kem stage")
    return encapsulation.hex(), plaintext.decode()


def hybrid_x25519_ml_kem_round_trip(text):
    sender_private = X25519PrivateKey.generate()
    receiver_private = X25519PrivateKey.generate()
    receiver_public_bytes = receiver_private.public_key().public_bytes(
        serialization.Encoding.Raw, serialization.PublicFormat.Raw
    )
    receiver_public = X25519PublicKey.from_public_bytes(receiver_public_bytes)
    classical_secret = sender_private.exchange(receiver_public)
    encapsulation_key, decapsulation_key = ML_KEM_768.keygen()
    quantum_secret, encapsulation = ML_KEM_768.encaps(encapsulation_key)
    combined = classical_secret + quantum_secret
    cipher = ChaCha20Poly1305(derive_key(combined, b"x25519-mlkem768 hybrid"))
    nonce = os.urandom(12)
    ciphertext = cipher.encrypt(nonce, text.encode(), b"hybrid stage")
    recovered_classical = receiver_private.exchange(sender_private.public_key())
    recovered_quantum = ML_KEM_768.decaps(decapsulation_key, encapsulation)
    recovered_combined = recovered_classical + recovered_quantum
    recovered_cipher = ChaCha20Poly1305(
        derive_key(recovered_combined, b"x25519-mlkem768 hybrid")
    )
    plaintext = recovered_cipher.decrypt(nonce, ciphertext, b"hybrid stage")
    return ciphertext.hex(), plaintext.decode()


def ml_dsa_sign_and_verify(text):
    public_key, secret_key = ML_DSA_65.keygen()
    signature = ML_DSA_65.sign(secret_key, text.encode())
    verified = ML_DSA_65.verify(public_key, text.encode(), signature)
    return signature.hex(), verified


def hash_and_hmac_verify(text):
    sha256_digest = hashlib.sha256(text.encode()).hexdigest()
    sha3_digest = hashlib.sha3_256(text.encode()).hexdigest()
    key = os.urandom(32)
    tag = hmac.new(key, text.encode(), hashlib.sha256).hexdigest()
    expected_tag = hmac.new(key, text.encode(), hashlib.sha256).hexdigest()
    verified = hmac.compare_digest(tag, expected_tag)
    return sha256_digest, sha3_digest, tag, verified
