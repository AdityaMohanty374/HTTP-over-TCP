class GET_PUT_HEAD:
    def __init__(self, method, req_url, version, host, user_agent, accept, accept_lang, origin, connection, content_lenght, body):
        self.method = method
        self.req_url = req_url
        self.version = version
        self.host = host
        self.user_agent = user_agent
        self.accept = accept
        self.accept_lang = accept_lang
        self.origin = origin
        self.connection = connection
        self.content_lenght = content_lenght
        self.body = body

class POST:
    def __init__(self, method, req_url, version, host, user_agent, content_type, content_lenght, auth, accept):
        self.method = method
        self.req_url = req_url
        self.version = version
        self.host = host
        self.user_agent = user_agent
        self.content_type = content_type
        self.content_lenght = content_lenght
        self.auth = auth
        self.accept = accept
        
class OPTIONS:
    def __init__(self, method, req_url, version, host, accept, accept_lang, accept_encoding, connection, origin, access_control_request_methods, access_control_request_headers):
        self.method = method
        self.req_url = req_url
        self.version = version
        self.host = host
        self.accept = accept
        self.accept_lang = accept_lang
        self.accept_encoding = accept_encoding
        self.connection = connection
        self.origin = origin
        self.access_control_request_methods = access_control_request_methods
        self.access_control_request_headers = access_control_request_headers

class DELETE:
    def __init__(self, method, req_url, version, host, auth, accept):
        self.method = method
        self.req_url = req_url
        self.version = version
        self.host = host
        self.auth = auth
        self.accept = accept

def write_gph_http(request:GET_PUT_HEAD):
    HEADERS = [
        ("Host", "host"),
        ("User-Agent", "user_agent"),
        ("Accept", "accept"),
        ("Accept-Language", "accept_lang"),
        ("Origin", "origin"),
        ("Connection", "connection"),
    ]
    with open("http_request.txt", "a") as f:
        f.write(f"{request.method.upper()} {request.req_url} {request.version}\r\n")
        for name, attr in HEADERS:
            f.write(f"{name}: {getattr(request, attr)}\r\n")
    
def write_options_http(request:OPTIONS):
    HEADERS = [
        ("Host", "host"),
        ("Accept", "accept"),
        ("Accept-Language", "accept_lang"),
        ("Connection", "connection"),
        ("Origin", "origin"),
        ("Access Control Request Method", "access_control_request_methods"),
        ("Access Control Request Header", "access_control_request_headers"),
    ]
    with open("http_request.txt", "a") as f:
        f.write(f"{request.method.upper()} {request.req_url} {request.version}\r\n")
        for name, attr in HEADERS:
            f.write(f"{name}: {getattr(request, attr)}\r\n")

def write_delete_http(request:DELETE):
    HEADERS = [
        ("Host", "host"),
        ("Authorization", "auth"),
        ("Accept", "accept"),
    ]
    with open("http_request.txt", "a") as f:
        f.write(f"{request.method.upper()} {request.req_url} {request.version}\r\n")
        for name, attr in HEADERS:
            f.write(f"{name}: {getattr(request, attr)}\r\n")

def write_post_http(request:POST):
    HEADERS = [
        ("Host", "host"),
        ("User-Agent", "user_agent"),
        ("Content-Type", "content_type"),
        ("Content-Length", "content_lenght"), 
        ("Authorization", "auth"),
        ("Accept", "accept"),
    ]
    with open("http_request.txt", "a") as f:
        f.write(f"{request.method.upper()} {request.req_url} {request.version}\r\n")
        for name, attr in HEADERS:
            f.write(f"{name}: {getattr(request, attr)}\r\n")

def make_obj_GPH(method, body):
    request = GET_PUT_HEAD(method, 
                input("Enter resource path: "), "HTTP/1.1", 
                input("Enter hostname(Domain): "), "Mozilla/5.0",
                input("Enter accepted MIME: "), "en_US, en:q=0.9", input("Enter origin: "),
                "keep_alive", len(body), body)
    return request

def make_obj_OPTIONS(method):
    request = OPTIONS(method, 
                input("Enter resource path: "), "HTTP/1.1",
                input("Enter hostname(Domain): "), 
                input("Enter accepted MIME: "), "en_US, en:q=0.9",
                input("Enter encodings: "), "keep_alive",
                input("Enter origin: "), input("Enter CORS Method to be sent: "),
                input("Enter CORS Headers to be sent: "))
    return request

def make_obj_DELETE(method):
    request = DELETE(method, 
                input("Enter resource path: "), "HTTP/1.1",
                input("Enter hostname(Domain): "), 
                input("Authorization [<user> <pwd>]:"), 
                input("Enter accepted MIME: "))
    return request

def make_obj_POST(method:str, body:bytes):
    request = POST(method, 
                input("Enter resource path: "), "HTTP/1.1",
                input("Enter hostname(Domain): "),"Mozilla/5.0",
                input("Enter MIME Type to send: "), len(list(body)),
                input("Authorization [<user> <pwd>]:"), 
                input("Enter accepted MIME: "))
    return request
    
def convert_to_bytes(path:str)->bytes:
    with open(path, "rb") as f:
        data = f.read()
    return data

def add_blank():
    with open("http_request.txt", "a") as f:
        f.write("\n")
        
def get(body:str)->None:
    request = make_obj_GPH("GET", body)
    write_gph_http(request)
    add_blank()

def put(body:str)->None:
    request = make_obj_GPH("PUT", body)
    write_gph_http(request)
    with open("http_request.txt", "a") as f:
        f.write(f"Content-Length: {request.content_lenght}\n\n")
        f.write(request.body+"\n\n")

def head(body:str)->None:
    request = make_obj_GPH("HEAD", "")
    write_gph_http(request)
    add_blank()

def delete()->None:
    request = make_obj_DELETE("DELETE")
    write_delete_http(request)
    add_blank()

def options()->None:
    request = make_obj_OPTIONS("OPTIONS")
    write_options_http(request)
    add_blank()

def post()->str:
    path = input("Enter the path to file: ")
    body = convert_to_bytes(path)
    request = make_obj_POST("POST", body)
    write_post_http(request)
    add_blank()
    with open("http_request.txt", "a") as f:
        f.write(path+"\n\n")
    return path