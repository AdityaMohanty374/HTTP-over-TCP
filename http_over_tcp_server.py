import socket
from HTTP_Server import HTTPResponse
import HTTP_Server
import http_body_parser

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 8080))
print("Waiting for connection...")
server.listen(1)
endpoint = b"\x00\xF1\xAB\x9B"
client, address = server.accept()
print("Connected by: ", address)

#logic for receiving request
request_data = b""
while endpoint not in request_data:
    chunk = client.recv(4096)
    if not chunk:
        break
    request_data+=chunk

request_boundary = request_data.find(b"\r\n\r\n")
request_header = request_data[:request_boundary].decode()
request_headers_dict = {}
bad_request = False
try:
    lines = request_header.split("\r\n")
    request_method, request_target, request_version = lines[0].split(" ")
    request_headers_dict = {}
    for line in lines[1:]:
        key = line.split(": ", 1)[0]
        value = line.split(": ", 1)[1]
        request_headers_dict[key] = value
except:
    bad_request=True

print("Method: ", request_method)
print("Target: ", request_target)
print("Version: ", request_version)
print(request_headers_dict)

if not bad_request:
    if "Content-Length" in request_headers_dict:
        body_length = int(request_headers_dict["Content-Length"])
        request_body = request_data[
            request_boundary + 4:
            request_boundary + 4 + body_length
        ]
        if "Content-Type" in request_headers_dict:
            http_body_parser.body_parser(
                request_body=request_body,
                content_type=request_headers_dict["Content-Type"]
            )
    else: 
        request_body = None



    #logic to send response
    response = HTTPResponse()
    response.assign_version(version=request_version)
    response.assign_status_code_reason_phrase(method=request_method, bad_request=bad_request, path=request_target, request_headers=request_headers_dict, request_body=request_body)
    response.assign_body(request_target)

    response = HTTP_Server.validate(response=response)

    response_header = f"{response.version} {response.status_code} {response.reason_phrase}\r\n"
    for key,value in response.headers.items():
        response_header+=f"{key}: {value}\r\n"
    response_header+="\r\n"

    HTTP_Server.save_response(response=response)

    client.sendall(response_header.encode())
    if response.body!=None:
        client.sendall(response.body)
else: 
    raise ConnectionError("Problem parsing the request")


client.close()
server.close()
