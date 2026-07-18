import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 9000))
server.listen(1)

print("Waiting for connection...")

conn, addr = server.accept()
print("Connected by", addr)

with open("http_get_received.txt", "wb") as f:
    while True:
        data = conn.recv(1024)
        if not data:
            break
        f.write(data)

conn.close()
server.close()