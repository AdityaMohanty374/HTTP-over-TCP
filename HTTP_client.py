from pathlib import Path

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
        self.req_url = input("Enter server URL: ")

    def add_header(self):
        key = input("Header Field Name: ").capitalize()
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

    @property
    def content_length(self):
        return len(self.body)

def validate(request:HTTPRequest):
    safelisted_CORS = ["Accept", "Accept-Language", "Content-Language", "Range", "Content-Type"]
    safelisted_content_type = ["application/x-www-form-urlencoded", "multipart/form-data", "text/plain"]
    cross_origin_flag = False
    if request.version!="HTTP/1.1":
        raise ValueError("Unsupported HTTP Version")
    if request.method not in ["GET", "PUT", "HEAD", "POST", "DELETE", "OPTIONS"]:
        raise ValueError("Unsupported Method")
    if "Host" not in request.headers.keys():
        raise ValueError("Host header required")
    #accept header isnt necessary
    '''
    if "Accept" not in request.headers.keys():
        raise ValueError("Accept header required")
    '''
    if request.body!=None:
        if "Content-Length" not in request.headers.keys():
            raise ValueError("Add content length")
        if "Content-Type" not in request.headers.keys():
            raise ValueError("Add content type")
        #Validating CORS Requests
        if request.headers["Content-Type"] not in safelisted_content_type: cross_origin_flag = True

    for header in request.headers.keys():
        if header not in safelisted_CORS:
            cross_origin_flag = True
            break
    if cross_origin_flag==True:
        print("Cross-Origin Implication detected, initiating preflight request")
        preflight_req=initiate_CORS_preflight(request=request, safe_CORS=safelisted_CORS)
        
def initiate_CORS_preflight(request:HTTPRequest, safe_CORS:list)->HTTPRequest:
    validate_origin(request)
    CORS_request=HTTPRequest(
                        method="OPTIONS", 
                        req_url=request.req_url,
                        version="HTTP/1.1")
    CORS_request.headers["Origin"] = request.headers["Origin"]
    CORS_request.headers["Access-Control-Request-Method"] = request.method
    CORS_request.headers["Access-Control-Request-Headers"] = [header for header in request.headers.keys() if header not in safe_CORS]
    #above logic simplifies as follows
    '''
    l = [] 
    for x in request.headers[]: 
        if x not in safe_cors[]: 
            l.append(x)
    '''
    validate_CORS_preflight(request=CORS_request)
    save_request(request=CORS_request)
    return CORS_request

def validate_CORS_preflight(request:HTTPRequest):
    if "Origin" not in request.headers.keys():
        raise ValueError("Origin header required")
    if "Access-Control-Request-Method" not in request.headers.keys():
        raise ValueError("Access-Control-Request-Method header required")
    if "Access-Control-Request-Headers" not in request.headers.keys():
        raise ValueError("Access-Control-Request-Headers header required")

def validate_origin(request:HTTPRequest):
    if "Origin" not in request.headers.keys():
        raise ValueError("Origin header required")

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

    if request.path!="":
        with open(folder/"body.bin", "wb") as f:
            f.write(request.body)
    