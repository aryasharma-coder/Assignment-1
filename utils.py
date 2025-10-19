
# utils.py
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import os, base64, json

# Generate RSA public/private key pair
def generate_rsa_keys():
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public_key = private_key.public_key()
    return private_key, public_key

# RSA encrypt using recipient's public key
def rsa_encrypt(public_key, message: bytes) -> bytes:
    return public_key.encrypt(
        message,
        padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()),
                     algorithm=hashes.SHA256(),
                     label=None)
    )

# RSA decrypt using own private key
def rsa_decrypt(private_key, ciphertext: bytes) -> bytes:
    return private_key.decrypt(
        ciphertext,
        padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()),
                     algorithm=hashes.SHA256(),
                     label=None)
    )

# Generate AES symmetric key (32 bytes = AES-256)
def generate_aes_key():
    return os.urandom(32)

# Encrypt message using AES key
def aes_encrypt(key, plaintext):
    iv = os.urandom(16)
    cipher = Cipher(algorithms.AES(key), modes.CFB(iv))
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(plaintext.encode()) + encryptor.finalize()
    return base64.b64encode(iv + ciphertext).decode()

# Decrypt AES message
def aes_decrypt(key, ciphertext_b64):
    data = base64.b64decode(ciphertext_b64)
    iv, ciphertext = data[:16], data[16:]
    cipher = Cipher(algorithms.AES(key), modes.CFB(iv))
    decryptor = cipher.decryptor()
    return (decryptor.update(ciphertext) + decryptor.finalize()).decode()

# Log messages to JSON file
def save_message(sender, receiver, ciphertext, plaintext):
    record = {"sender": sender, "receiver": receiver,
              "ciphertext": ciphertext, "plaintext": plaintext}
    try:
        data = json.load(open("messages.json", "r"))
    except FileNotFoundError:
        data = []
    data.append(record)
    json.dump(data, open("messages.json", "w"), indent=4)
