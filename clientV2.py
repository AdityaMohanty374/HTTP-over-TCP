from pathlib import Path

class HTTPRequest:
    def __init__(self, method:str, req_url:str, version:str, path:str, headers:dict, body:bytes):
        self.method = method
        self.req_url = req_url
        self.version = version
        self.path = path
        self.headers = headers
        self.body = body


    def add_method(self):
        self.method = input("Method(GET, PUT, HEAD, POST, DELETE, OPTIONS): ").upper()

    def add_url(self):
        self.req_url = input("Enter Server Url: ")

    def add_header(self):
        key = input("Field Name: ")
        value = input("Field Value: ")
        self.headers[key] = value

    def add_version(self):
        self.version = "HTTP/"+input("HTTP Version: ")

    def add_path(self):
        self.path = input("")

    def convert_to_bytes(path):
        with open(path, "rb") as f:
            data = f.read()
        return data

    def add_body(self):
        self.body = self.convert_to_bytes(self.path)

def validate(request:HTTPRequest):
    if request.version!="HTTP/1.1":
        raise ValueError("Unsupported HTTP Version")
    if request.method not in ["GET", "PUT", "HEAD", "POST", "DELETE", "OPTIONS"]:
        raise ValueError("Unsupported Method")
    if "Host" not in request.headers.keys():
        raise ValueError("Host header required")
    if "Accept" not in request.headers.keys():
            raise ValueError("Accept header required")

def validate_CORS_preflight(request:HTTPRequest):
    if "Origin" not in request.headers.keys():
        raise ValueError("Origin header required")
    if "Access-Control-Request-Method" not in request.headers.keys():
        raise ValueError("Access-Control-Request-Method required")
    if "Access-Control-Request-Headers" not in request.headers.keys():
        raise ValueError("Access-Control-Request-Headers required")

def validate_CORS_request(request:HTTPRequest):
    if "Origin" not in request.headers.keys():
        raise ValueError("Origin header required")

def save_request(request:HTTPRequest, path):
    num = 1
    while Path(f"history/request_{num:03d}").exists():
        num+=1

    folder = Path(f"history/request_{num:03d}")
    folder.mkdir(parents=True)

    with open(folder/"header.txt", "w") as f:
        f.write(f"{request.method} {request.req_url} {request.version}\r\n")
        for key in request.headers.keys():
            f.write(f"{key}: {request.headers[key]}\r\n")

    if path!="":
        body = HTTPRequest.convert_to_bytes(path)
        with open(folder/"body.bin", "wb") as f:
            f.write(body)
    