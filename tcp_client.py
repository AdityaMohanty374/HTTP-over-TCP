import socket
import client
import os
import struct

def main():
    client_tcp = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_tcp.connect(("localhost", 8080))

    method = input("WELCOME TO THE INTERNET, Opt for a request type(GET, POST, PUT, OPTIONS, DELETE, HEAD): \n")
    match method.lower():
        case "get":     client.get("")
        case "put":     client.put(input("Enter the body: "))
        case "head":    client.head("")
        case "delete":  client.delete()
        case "options": client.options()
        case "post":    path = client.post()
        case _:         print("Undefined Method")
    
    with open("http_request.txt", "rb") as f:
        while c := f.read(1024):
            client_tcp.sendall(c)
    client_tcp.sendall(b"\x00\xFF\xDE\xAD")  # delimiter
    if method.lower()=="POST":
        with open(path, "rb") as f:
            data = f.read()
            size = len(data)
        # Send 8-byte header with file size
        client_tcp.sendall(struct.pack("!Q", size))
        client_tcp.sendall(data)
    
    client_tcp.close()

if __name__ == "__main__":
    main()