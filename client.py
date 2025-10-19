# client.py
import socket, threading, base64
from utils import *

HOST = '127.0.0.1'
PORT = 5050

def receive_messages(conn, aes_key, name):
    while True:
        data = conn.recv(4096)
        if not data:
            break
        msg = data.decode()
        print(f"\n[ENCRYPTED MESSAGE]: {msg}")
        plaintext = aes_decrypt(aes_key, msg)
        print(f"[DECRYPTED MESSAGE]: {plaintext}\n")
        save_message("peer", name, msg, plaintext)

def main():
    name = input("Enter your name (Alice/Bob): ")
    conn = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    conn.connect((HOST, PORT))
    conn.sendall(name.encode())

    private_key, public_key = generate_rsa_keys()
    print(f"[{name}] RSA keys generated successfully.")

    if name.lower() == "alice":
        aes_key = generate_aes_key()
        print("[Alice] AES session key generated.")
        print("Share this AES key (base64) with Bob manually:\n")
        print(base64.b64encode(aes_key).decode())
    else:
        aes_key_b64 = input("Enter AES key received from Alice (base64): ")
        aes_key = base64.b64decode(aes_key_b64)

    threading.Thread(target=receive_messages, args=(conn, aes_key, name), daemon=True).start()

    while True:
        msg = input(f"{name}: ")
        if msg.lower() == "exit":
            break
        ciphertext = aes_encrypt(aes_key, msg)
        conn.sendall(ciphertext.encode())
        save_message(name, "peer", ciphertext, msg)

    conn.close()

if __name__ == "__main__":
    main()
