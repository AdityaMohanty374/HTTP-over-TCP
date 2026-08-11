from HTTP_client import HTTPRequest
import HTTP_client
import socket
import http_body_parser

request = HTTPRequest()
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 8080))

#logic for sending request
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
if request.method=="PUT":
    request.add_body_from_CLI()
else:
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

#logic to receive response
while endpoint not in response_data:
    chunk = client.recv(4096)
    if not chunk:
        break
    response_data+=chunk

response_boundary = response_data.find(b"\r\n\r\n")
response_headers = response_data[:response_boundary].decode()

bad_response = False
try:
    lines = response_headers.split("\r\n")
    response_ver, response_status_code, response_rp = lines[0].split(" ", 2)
    response_headers_dict = {}
    for line in lines[1:]:
        key = line.split(": ", 1)[0]
        value = line.split(": ", 1)[1]
        response_headers_dict[key] = value
except:
    bad_response = True
    raise SyntaxError("Response Parsing Error: Bad Response")

print("Status Code: ", response_status_code)
print(response_headers_dict)

if response_status_code not in {"204", "404"}:
    body_length = int(response_headers_dict["Content-Length"])
    response_body = response_data[response_boundary+4:response_boundary+4+body_length]
    if response_status_code == "200":
        http_body_parser.body_parser(request_body=response_body, content_type=response_headers_dict["Content-Type"])
else: 
    print("No body received")

client.close()
