from HTTP_client import HTTPRequest
import HTTP_client
import socket

request = HTTPRequest()
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 8081))
response_data = b""
request.add_method()
request.add_url()
request.add_version()
request.add_path()
button = 0
while True:
    request.add_header()
    button = input("Enter 1 to end headers or not 1 to add more: ")
    if button=="1": break

request.add_body()
request = HTTP_client.validate(request=request)
HTTP_client.save_request(request=request)

headers = f"{request.method} {request.req_url} {request.version}\r\n"

for key, value in request.headers.items():
    headers+=f"{key}: {value}\r\n"
headers+="\r\n"
headers = headers.encode()
endpoint = b"\x00\xF1\xAB\x9B"
body = request.body

client.sendall(headers)
if body!=None: client.sendall(body)
client.sendall(endpoint)

while endpoint not in response_data:
    chunk = client.recv(4096)
    if not chunk:
        break
    response_data+=chunk

response_boundary = response_data.find(b"\r\n\r\n")
response_headers = response_data[:response_boundary].decode()

lines = response_headers.split("\r\n")
_, response_status_code, _ = lines[0].split(" ")
name = []
value = []
for line in lines[1:]:
    name.append(line.split(": ", 1)[0])
    value.append(line.split(": ", 1)[1])

print("Status Code: ", response_status_code)
print(name)
print(value)
body_length = int(value[name.index("Content-Length")])
response_body = response_data[response_boundary+4:response_boundary+4+body_length]
if response_status_code == "200":
    with open("received.pdf", "wb") as f:
        f.write(response_body)
    print("PDF Saved")

client.close()
