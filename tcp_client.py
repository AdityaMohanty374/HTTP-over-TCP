import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 9000))

with open("http_get.txt", "rb") as f:
    while c := f.read(1024):
        client.sendall(c)

with open("cat_received", "wb") as f:
    while True:
        data = client.recv(1024)
        if not data:
            break
        f.write(data)
        
client.close()