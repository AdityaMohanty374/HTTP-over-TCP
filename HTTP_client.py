from pathlib import Path
import Extract
import http_body_parser
import socket

class HTTPRequest:
    def __init__(self, method="", req_url="", version="", path="", headers=None, body=None):
        self.method = method
        self.req_url = req_url
        self.version = version
        self.path = path
        self.headers = headers if headers is not None else {}
        self.body = body

    def add_method(self):
        self.method = input("Method(GET, PUT, HEAD, POST, DELETE, OPTIONS): ").upper()

    def add_url(self):
        self.req_url = input("Enter target: ")

    def add_header(self):
        while True:
            key = input("Header Field Name (Type end to finish): ")
            if key.lower() == "end": 
                return
            value = input("Header Field Value: ")
            self.headers[key] = value

    def add_version(self):
        self.version = "HTTP/"+input("HTTP Version: ")

    def add_path(self):
        self.path = input("Filepath (If no file then press enter): ")

    @staticmethod
    def convert_to_bytes(path):
        with open(path, "rb") as f:
            data = f.read()
        return data

    def add_body(self):
        if self.path!="":
            self.body = self.convert_to_bytes(self.path)

    def add_body_from_CLI(self):
        self.body = input("Write the body text: ").encode()

    @property
    def content_length(self):
        return len(self.body)


def validate(request:HTTPRequest)->tuple[HTTPRequest, HTTPRequest|None]:
    safelisted_CORS_headers = {"accept", "accept-language", "content-language", "range", "content-type"}
    safelisted_CORS_methods = {"GET", "HEAD", "POST"}
    safelisted_content_type = {"application/x-www-form-urlencoded", "multipart/form-data", "text/plain"}
    CORS_flag = False
    initiate_CORS_preflight_flag = False
    if request.version!="HTTP/1.1":
        print("Unsupported HTTP version, enforcing HTTP/1.1")
        request.version = "HTTP/1.1"

    if request.method not in {"GET", "PUT", "HEAD", "POST", "DELETE", "OPTIONS"}:
        raise ValueError("Unsupported Method")
    
    if "Host" not in request.headers.keys():
        print("Add \"Host\" header..")
        request.add_header()

    if request.body != None:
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
        if "Content-Length" not in request.headers: request.headers["Content-Length"] = request.content_length
        if "Content-Type" not in request.headers: 
            print(CONTENT_TYPES)
            request.headers["Content-Type"] = input("Choose(Type) Content-Type<type>/<subtype> from above: ")
        if request.headers["Content-Type"] not in CONTENT_TYPES:
            raise TypeError("Unsupported Content Type")

    if "Origin" in request.headers.keys():
        CORS_flag = True
    if request.body is not None:
        if "Content-Length" not in request.headers.keys():
            request.headers["Content-Length"] = request.content_length
    if CORS_flag:
        print("Cross-Origin Implication detected, Checking preflight request requirements...")
        if request.method not in safelisted_CORS_methods:
            initiate_CORS_preflight_flag = True
        for header in request.headers.keys():
            if header.lower() not in safelisted_CORS_headers and header.lower()!="origin": 
                initiate_CORS_preflight_flag = True
        if "Content-Type" in request.headers.keys():
            if request.headers["Content-Type"] not in safelisted_content_type:
                initiate_CORS_preflight_flag = True
        if initiate_CORS_preflight_flag:
            preflight_req=initiate_CORS_preflight(request=request, safe_CORS_headers=safelisted_CORS_headers)
            return request, preflight_req
    return request, None
    
        
def initiate_CORS_preflight(request:HTTPRequest, safe_CORS_headers:set)->HTTPRequest:
    forbidden_headers = {
        "accept-charset",
        "accept-encoding",
        "access-control-request-headers",
        "access-control-request-method",
        "connection",
        "content-length",
        "cookie",
        "cookie2",
        "date",
        "dnt",
        "expect",
        "host",
        "keep-alive",
        "origin",
        "referer",
        "te",
        "trailer",
        "transfer-encoding",
        "upgrade",
        "via"
    }
    CORS_request=HTTPRequest(method="OPTIONS", req_url=request.req_url,version="HTTP/1.1")
    CORS_request.headers["Origin"] = request.headers["Origin"]
    CORS_request.headers["Access-Control-Request-Method"] = request.method
    CORS_request.headers["Access-Control-Request-Headers"] = ", ".join([
        header 
        for header in request.headers.keys() 
        if header.lower() not in safe_CORS_headers 
        and header.lower() not in forbidden_headers
        ])
    #above logic simplifies as follows
    '''
    l = [] 
    for x in request.headers[]: 
        if x not in safe_cors[] and not "Origin": 
            l.append(x)
    '''
    validate_CORS_preflight(request=CORS_request)
    return CORS_request

def validate_CORS_preflight(request:HTTPRequest):
    if "Access-Control-Request-Method" not in request.headers.keys():
        raise ValueError("Access-Control-Request-Method header required")
    if "Access-Control-Request-Headers" not in request.headers.keys():
        raise ValueError("Access-Control-Request-Headers header required")

def save_request(request:HTTPRequest):
    num = 1
    while Path(f"history/request_{num:03d}").exists():
        num+=1

    folder = Path(f"history/request_{num:03d}")
    folder.mkdir(parents=True)

    with open(folder/"header.txt", "w") as f:
        f.write(f"{request.method} {request.req_url} {request.version}\r\n")
        for key in request.headers.keys():
            f.write(f"{key}: {request.headers[key]}\r\n")
        f.write("\r\n")

    if request.body is not None:
        with open(folder/"body.bin", "wb") as f:
            f.write(request.body)
    
def build()-> tuple[HTTPRequest, HTTPRequest|None]:
    request = HTTPRequest()
    request.add_method()
    request.add_url()
    request.add_version()
    request.add_path()
    request.add_header()
    if request.method=="PUT":
        request.add_body_from_CLI()
    else:
        request.add_body()
    request, preflight_request = validate(request=request)
    if preflight_request is not None:
        save_request(request=preflight_request)
        save_request(request=request)
    else:
        save_request(request=request)
    return request, preflight_request

def serialize(request:HTTPRequest, preflight_request:HTTPRequest | None)->tuple[bytes, bytes | None]:
    if preflight_request is not None:
        preflight_headers = f"{preflight_request.method} {preflight_request.req_url} {preflight_request.version}\r\n"
        for key, value in preflight_request.headers.items():
            preflight_headers+=f"{key}: {value}\r\n"
        preflight_headers+="\r\n"
        preflight_headers = preflight_headers.encode()
    else:
        preflight_headers = None

    request_headers = f"{request.method} {request.req_url} {request.version}\r\n"
    for key, value in request.headers.items():
        request_headers+=f"{key}: {value}\r\n"
    request_headers+="\r\n"
    request_headers = request_headers.encode()

    return request_headers, preflight_headers

def receiveResponse(responseData:bytes, endpoint:bytes, client:socket)->tuple[dict, str, bytes|None]:
    responseData=b""
    while endpoint not in responseData:
        chunk = client.recv(4096)
        if not chunk:
            break
        responseData+=chunk

    responseBoundary = responseData.find(b"\r\n\r\n")
    responseHeaders = responseData[:responseBoundary].decode()
    responseHeadersDict, responseStatusCode = Extract.response(response_headers=responseHeaders)
    responseBody = b""
    print(responseHeadersDict)
    print(responseStatusCode)
    if "Content-Length" in responseHeadersDict:
        bodyLength = int(responseHeadersDict["Content-Length"])
        responseBody = responseData[responseBoundary+4:responseBoundary+4+bodyLength]
        if responseStatusCode == "200":
            http_body_parser.bodyParser(request_body=responseBody, content_type=responseHeadersDict["Content-Type"])
    else:
        responseBody = None
        print("No body received")

    return responseHeadersDict, responseStatusCode, responseBody