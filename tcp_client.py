import socket
import client
import os

def main():
    client_tcp = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_tcp.connect(("localhost", 8080))

    method = input("WELCOME TO THE INTERNET, Opt for a request type(GET, POST, PUT, OPTIONS, DELETE, HEAD)")
    match method.lower():
        case "get":     client.get("")
        case "put":     client.put(input("Enter the body: "))
        case "head":    client.head("")
        case "delete":  client.delete()
        case "options": client.options()
        case "post":    path = client.post()
        case _:         print("Undefined Method")
    
    if method.lower()=="POST":
        with open(path, "rb") as f:
            while c:=f.read(1024):
                client_tcp.sendall(c)
    with open("http_request.txt", "rb") as f:
        while c := f.read(1024):
            client_tcp.sendall(c)
    '''
    with open("cat_received", "wb") as f:
        while True:
            data = client_tcp.recv(1024)
            if not data:
                break
            f.write(data)
    '''
    client_tcp.close()

if __name__ == "__main__":
    main()