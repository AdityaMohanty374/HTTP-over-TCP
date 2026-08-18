import socket
import struct

def recvall(sock, n):
    """Read exactly n bytes from socket."""
    data = bytearray()
    while len(data) < n:
        packet = sock.recv(n - len(data))
        if not packet:
            raise ConnectionError("Connection closed unexpectedly")
        data.extend(packet)
    return bytes(data)

def main():
    DELIMITER = b"\x00\xFF\xDE\xAD"
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("localhost", 8080))
    server.listen(1)

    print("Waiting for connection...")

    conn, addr = server.accept()
    print("Connected by", addr)
    buffer = bytearray()
    while True:
        chunk = conn.recv(1024)
        if not chunk:
            break
        buffer.extend(chunk)
        if DELIMITER in buffer:
            break
    with open("http_get_received.txt", "wb") as f:
        f.write(buffer)

    # Now read the second file's size header
    # Read 8-byte size header
    size_bytes = recvall(conn, 8)
    file_size = struct.unpack("!Q", size_bytes)[0]
    # Read exactly file_size bytes
    file_data = recvall(conn, file_size)

    with open("received_image.jpg", "wb") as f:
        f.write(file_data)

    conn.close()
    server.close()

if __name__=="__main__":
    main()