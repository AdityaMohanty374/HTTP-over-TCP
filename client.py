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

def write_http_mssg(request:GET_PUT_HEAD):
    with open("http_request.txt", "a") as f:
        f.write(request.method.upper()+" "+request.req_url+" "+request.version+"\n")
        f.write("Host: "+request.host+"\n")
        f.write("User-Agent: "+request.user_agent+"\n")
        f.write("Accept: "+request.accept+"\n")
        f.write("Accept-Language: "+request.accept_lang+"\n")
        f.write("Origin: "+request.origin+"\n")
        f.write("Connection: "+request.connection+"\n")
    
def write_preflight_http_check(request:OPTIONS):
    with open("http_request.txt", "a") as f:
        f.write(request.method.upper()+" "+request.req_url+" "+request.version+"\n")
        f.write("Host: "+request.host+"\n")
        f.write("Accept: "+request.accept+"\n")
        f.write("Accept-Language: "+request.accept_lang+"\n")
        f.write("Accept-Encoding: "+request.accept_encoding+"\n")
        f.write("Connection: "+request.connection+"\n")
        f.write("Origin: "+request.origin+"\n")
        f.write("Access Control Request Method: "+request.access_control_request_methods+"\n")
        f.write("Access Control Request Header: "+request.access_control_request_headers+"\n")
        f.write("\n")

def write_delete_http(request:DELETE):
    with open("http_request.txt", "a") as f:
        f.write(request.method.upper()+" "+request.req_url+" "+request.version+"\n")
        f.write("Host: "+request.host+"\n")
        f.write("Authorization: "+request.auth+"\n")
        f.write("Accept: "+request.accept+"\n")

def write_post_http(request:POST):
    with open("http_request.txt", "a") as f:
        f.write(request.method.upper()+" "+request.req_url+" "+request.version+"\n")
        f.write("Host: "+request.host+"\n")
        f.write("User-Agent: "+request.user_agent+"\n")
        f.write("Content-Type: "+request.content_type+"\n")
        f.write(f"Content-Length: {request.content_lenght} \n")
        f.write("Authorization: "+request.auth+"\n")
        f.write("Accept: "+request.accept+"\n")

def make_obj(method, body):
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