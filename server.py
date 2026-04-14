import socket

def start_server():
    host = "127.0.0.1"
    port = 8080

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((host, port))
    server.listen(5)

    print(f"Server running on {host}:{port}")

    while True:
        client_socket, addr = server.accept()
        print(f"Connection from {addr}")

        response = """HTTP/1.1 200 OK\r
Server: Apache/2.4.41 (Custom Server)\r
Content-Type: text/html\r
\r
Hello from custom server!
"""

        client_socket.send(response.encode())
        client_socket.close()

if __name__ == "__main__":
    start_server()