import socket
import threading


def send_and_receive(text):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("127.0.0.1", 0))
    server.listen(1)
    port = server.getsockname()[1]
    received = {}

    def serve():
        connection, _ = server.accept()
        data = b""
        while True:
            chunk = connection.recv(4096)
            if not chunk:
                break
            data += chunk
        received["body"] = data.decode()
        connection.sendall(b"ACK")
        connection.close()
        server.close()

    thread = threading.Thread(target=serve, daemon=True)
    thread.start()
    client = socket.create_connection(("127.0.0.1", port))
    client.sendall(text.encode())
    client.shutdown(socket.SHUT_WR)
    ack = client.recv(4096)
    client.close()
    thread.join(timeout=5)
    if ack != b"ACK":
        raise RuntimeError("transport acknowledgement failed")
    return received["body"]
