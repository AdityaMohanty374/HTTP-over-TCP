from pathlib import Path
import datetime

ROOT = "/home/aditya_mohanty/Desktop"
STATUS_CODES = {
        200: "OK",
        201: "Created",
        204: "No Content",
        400: "Bad Request",
        403: "Forbidden",
        404: "Not Found",
        405: "Method Not Allowed",
        500: "Internal Server Error",
        501: "Not Implemented",
        505: "HTTP Version Not Supported"
    }
FORBIDDEN_METHODS = {"TRACE", "PATCH", "CONNECT"}

class HTTPResponse:
    def __init__(self, version="", status_code=-1, reason_phrase="", headers=None, body=None):
        self.version=version
        self.status_code=status_code
        self.reason_phrase=reason_phrase
        self.headers=headers if headers is not None else {}
        self.body=body

    def assign_version(self, version):
        self.version = version

    def assign_status_code_reason_phrase(self, method, bad_request, path:str):
        if bad_request:
            self.status_code = 400
            self.reason_phrase = STATUS_CODES[self.status_code]
            return
        if self.version!="HTTP/1.1":
            self.status_code = 505
            self.reason_phrase = STATUS_CODES[self.status_code]
            return
        if method == "GET":
            if Path(ROOT+path).exists():
                #File found and successfully served
                self.status_code = 200
            else:
                #Request resource wasnt found
                self.status_code = 404
            self.reason_phrase = STATUS_CODES[self.status_code]
            return
        if method=="PUT" or method=="POST":
            if Path(ROOT+path).exists():
                #Resource successfully created (mainly for POST/PUT)
                self.status_code = 201
            else: 
                self.status_code = 200
            self.reason_phrase = STATUS_CODES[self.status_code]
            return
        if method in FORBIDDEN_METHODS:
            #You received a method/feature your server doesn't implement
            self.status_code = 501
            self.reason_phrase = STATUS_CODES[self.status_code]
            return
        if method not in {"GET", "PUT", "POST", "DELETE", "OPTIONS"}: #HEAD not implemented
            #You received a method/feature your server doesn't implement
            self.status_code = 405
            self.reason_phrase = STATUS_CODES[self.status_code]
            return
        if Path(ROOT+path).is_relative_to(Path(ROOT+"/Forbidden")):
            #Access Denied
            self.status_code = 403
            self.reason_phrase = STATUS_CODES[self.status_code]
            return
        #server error wont crash the code, instead the client gets the notification
        self.status_code = 500
        self.reason_phrase = STATUS_CODES[self.status_code]

    def assign_header(self):
        key = input("Header Field Name: ")
        value = input("Header Value Name: ")
        self.headers[key] = value

    @staticmethod
    def convert_to_bytes(path):
            with open(path, "rb") as f:
                data = f.read()
            return data
    
    def assign_body(self, path):
        if self.status_code not in [204, 404]:
            self.body = self.convert_to_bytes(ROOT+path)
            return
        self.body=None

    @property
    def content_length(self):
        return len(self.body)

def validate(response:HTTPResponse)->HTTPResponse:
    allowed_methods = {"GET", "PUT", "POST", "DELETE", "OPTIONS"}
    if response.status_code not in STATUS_CODES:
        raise ValueError("Undefined Status Code")
    if response.status_code==204:
        if response.body is not None:
            raise ValueError("204 Response cannot contain a body")
    if response.status_code//100==1:
        if response.body is not None:
            raise ValueError("1xx response cannot contain a body")
    if response.status_code==304:
        if response.body is not None:
            raise ValueError("304 response cannot contain a body")

    if response.body is not None:
        response.headers["Content-Length"] = str(response.content_length)

    if response.status_code == 405:
        response.headers["Allow"]=", ".join(allowed_methods)

    if "Date" not in response.headers.keys():
        response.headers["Date"] = datetime.datetime.now()
    return response

def save_response(response:HTTPResponse):
    num = 1;

    while Path(f"history/response_{num:03d}").exists():
        num+=1

    folder = Path(f"history/response_{num:03d}")
    folder.mkdir(parents=True)

    with open(folder/"header.txt", "w") as f:
        f.write(f"{response.version} {response.status_code} {response.reason_phrase}\r\n")
        for key, value in response.headers.items():
            f.write(f"{key}: {value}\r\n")
        f.write("\r\n")

    if response.body is not None:
        with open(folder/"body.bin", "wb") as f:
            f.write(response.body)
    
                

    
