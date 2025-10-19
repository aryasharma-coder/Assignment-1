import socket, threading

HOST = '127.0.0.1'
PORT = 5050
clients = {}

def handle_client(conn, addr):
    name = conn.recv(1024).decode()
    clients[name] = conn
    print(f"[SERVER] {name} connected from {addr}")

    while True:
        try:
            data = conn.recv(4096)
            if not data:
                break
            print(f"[SERVER LOG] Encrypted message received: {data.decode(errors='ignore')}")
            for cname, cconn in clients.items():
                if cname != name:
                    cconn.sendall(data)
        except:
            break
    conn.close()
    del clients[name]

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    print("[SERVER STARTED] Waiting for clients...")
    while True:
        conn, addr = server.accept()
        threading.Thread(target=handle_client, args=(conn, addr)).start()

if __name__ == "__main__":
    start_server()
