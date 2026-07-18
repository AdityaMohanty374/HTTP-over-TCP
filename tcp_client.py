import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 9000))

with open("http_get.txt", "rb") as f:
    while c := f.read(1024):
        client.sendall(c)
        
client.close()