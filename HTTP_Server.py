from pathlib import Path
import datetime
import socket
import Extract
import http_body_parser

ROOT = "ROOTdir" #to be assigned
STATUS_CODES = {
    200: "OK",
    201: "Created",
    204: "No Content",
    400: "Bad Request",
    401: "Unauthorized",
    403: "Forbidden",
    404: "Not Found",
    405: "Method Not Allowed",
    500: "Internal Server Error",
    501: "Not Implemented",
    505: "HTTP Version Not Supported"
    }
FORBIDDEN_METHODS = {"TRACE", "PATCH", "CONNECT"}
ALLOWED_ORIGIN = {
    "http://example.com",
    "http://myfrontend.com",
    "http://joe-hardware.com"
    }
ALLOWED_HEADERS = {
    "accept",
    "accept-language",
    "content-language",
    "content-type",
    "authorization",
    "cache-control",
    "if-match",
    "if-none-match",
    "if-modified-since",
    "if-unmodified-since",
    "range",
    "x-requested-with",
}
ALLOWED_METHODS = {
    "GET",
    "POST",
    "PUT",
    "DELETE",
    "OPTIONS"
}
CONTENT_TYPES = {
    "text/plain",
    "text/html",
    "application/json",
    "application/pdf",
    "image/png",
    "image/jpeg",
    "image/gif",
    "audio/mpeg",
    "video/mp4"
}    
ALLOWED_USERS = {
    "Aditya": "adi123",
    "cow": "moo12",
    "dog": "woofwoof",
    "cat": "meow69",
    "bro": "imhim"
}

class HTTPResponse:
    def __init__(self, version="", status_code=-1, reason_phrase="", headers=None, body=None):
        self.version=version
        self.status_code=status_code
        self.reason_phrase=reason_phrase
        self.headers=headers if headers is not None else {}
        self.body=body

    def assign_version(self, version):
        self.version = version

    def assign_status_code_reason_phrase(self, method:str, bad_request:bool, path:str, request_headers:dict, request_body):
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
        
        if method == "OPTIONS":
            #check for origin
            if request_headers["Origin"] not in ALLOWED_ORIGIN:
                self.headers["Access-Control-Allow-Origin"] = ", ".join([origin for origin in ALLOWED_ORIGIN])
            else:
                self.headers["Access-Control-Allow-Origin"] = request_headers["Origin"]
            
            #check for methods
            if request_headers["Access-Control-Request-Method"] not in ALLOWED_METHODS:
                self.headers["Access-Control-Allow-Methods"] = ", ".join([method for method in ALLOWED_METHODS])
            else:
                self.headers["Access-Control-Allow-Methods"] = request_headers["Access-Control-Request-Method"]
            
            #check for headers
            if request_headers["Access-Control-Request-Headers"].lower() not in ALLOWED_HEADERS:
                self.headers["Access-Control-Allow-Headers"] = ", ".join([header for header in ALLOWED_HEADERS])
            else:
                self.headers["Access-Control-Allow-Headers"] = request_headers["Access-Control-Request-Headers"]

            self.status_code = 204
            self.reason_phrase = STATUS_CODES[self.status_code]
            return
            
        if method=="PUT": #PUT only implements text documents here
            if Path(ROOT+path).exists():
                self.status_code = 200
            else:
                self.status_code = 201

            with open(Path(ROOT+path), "wb") as f:
                f.write(request_body)
            self.reason_phrase = STATUS_CODES[self.status_code]
            return
        
        if method == "POST":
            if "Authorization" not in request_headers:
                self.status_code=401
            else:
                user = request_headers["Authorization"].split()[0]
                pwd = request_headers["Authorization"].split()[1]
                if user not in ALLOWED_USERS:
                    self.status_code=403
                else:
                    if ALLOWED_USERS[user] != pwd:
                        self.status_code=403
                    else:
                        if not Path(ROOT+path).exists():
                            self.status_code = 201
                        else: 
                            self.status_code = 200

                        with open(Path(ROOT+path), "wb") as f:
                            f.write(request_body)
            self.reason_phrase = STATUS_CODES[self.status_code]
            return
        if method == "DELETE":
            if "Authorization" not in request_headers:
                self.status_code=401
            else:
                user = request_headers["Authorization"].split()[0]
                pwd = request_headers["Authorization"].split()[1]
                if user not in ALLOWED_USERS:
                    self.status_code=403
                else:
                    if ALLOWED_USERS[user] != pwd:
                        self.status_code=403
                    else:
                        if Path(ROOT+path).exists():
                            Path(ROOT+path).unlink()
                            self.status_code = 204
                        else:
                            self.status_code = 404
            self.reason_phrase = STATUS_CODES[self.status_code]
            return 
        
        if method in FORBIDDEN_METHODS:
            #You received a method/feature your server doesn't allow
            self.status_code = 501
            self.reason_phrase = STATUS_CODES[self.status_code]
            return
        if method not in {"GET", "PUT", "POST", "DELETE", "OPTIONS"}: #HEAD not implemented
            #You received a method/feature your server doesn't implement
            self.status_code = 405
            self.reason_phrase = STATUS_CODES[self.status_code]
            return
        if Path(ROOT+path).is_relative_to(Path(ROOT+"/Forbidden")): #can be changed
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

def validate(response:HTTPResponse, path:str)->HTTPResponse:
    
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
    if response.status_code==201:
        response.headers["Location"] = ROOT+path

    if response.body is not None:
        response.headers["Content-Length"] = str(response.content_length)
        print(CONTENT_TYPES)
        response.headers["Content-Type"] = input("Choose(Type) Content-Type<type>/<subtype> from above: ")
        if response.headers["Content-Type"] not in CONTENT_TYPES:
            raise TypeError("Unsupported Content Type")

    if response.status_code == 405:
        response.headers["Allow"]=", ".join(ALLOWED_METHODS)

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
    
def receiveRequest(
        requestData:bytes, 
        endpoint:bytes, 
        client:socket
        ) -> tuple[dict, str, str, str, bool, bytes|None]:
    requestData=b""
    while endpoint not in requestData:
        chunk = client.recv(4096)
        if not chunk:
            break
        requestData+=chunk

    requestBoundary = requestData.find(b"\r\n\r\n")
    requestHeaders = requestData[:requestBoundary].decode()
    requestHeadersDict, requestMethod, requestTarget, requestVersion, badRequest = Extract.request(request_headers=requestHeaders)

    if not badRequest:
        if "Content-Length" in requestHeadersDict:
            bodyLength = int(requestHeadersDict["Content-Length"])
            requestBody = requestData[
                requestBoundary + 4:
                requestBoundary + 4 + bodyLength
            ]
            if "Content-Type" in requestHeadersDict:
                http_body_parser.bodyParser(
                    body=requestBody,
                    content_type=requestHeadersDict["Content-Type"]
                )
        else: 
            requestBody = None

        return requestHeadersDict, requestMethod, requestTarget, requestVersion, badRequest, requestBody

    else:
        raise InterruptedError("Problem parsing the request")
    
def build(
        requestVersion:str,
        requestMethod:str,
        requestTarget:str,
        badRequest:bool,
        requestHeadersDict:str,
        requestBody) -> HTTPResponse:
    
    response = HTTPResponse()
    response.assign_version(version=requestVersion)
    response.assign_status_code_reason_phrase(
        method=requestMethod, 
        bad_request=badRequest, 
        path=requestTarget, 
        request_headers=requestHeadersDict, 
        request_body=requestBody
        )
    if requestMethod not in {"PUT", "POST", "OPTIONS", "DELETE"}:
        response.assign_body(requestTarget)

    response = validate(
        response=response, 
        path=requestTarget
        )
    return response

def serialize(response:HTTPResponse)->bytes:
    responseHeaders = f"{response.version} {response.status_code} {response.reason_phrase}\r\n"
    for key,value in response.headers.items():
        responseHeaders+=f"{key}: {value}\r\n"
    responseHeaders+="\r\n"
    
    save_response(response=response)

    return responseHeaders.encode()

        
