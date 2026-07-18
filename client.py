class web_client:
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

class preflight_request:#OPTIONS
    def __init__(self, method, req_url, version, host, accept, accept_lang, accept_encoding, connection, origin, access_control_request_method, access_control_request_headers):
        self.method = method
        self.req_url = req_url
        self.version = version
        self.host = host
        self.accept = accept
        self.accept_lang = accept_lang
        self.accept_encoding = accept_encoding
        self.connection = connection
        self.origin = origin
        self.access_control_request_method = access_control_request_method
        self.access_control_request_headers = access_control_request_headers

def write_http_mssg(request:web_client):
    with open("http_request.txt", "a") as f:
        f.write(request.method+" "+request.req_url+" "+request.version+"\n")
        f.write("Host: "+request.host+"\n")
        f.write("User-Agent: "+request.user_agent+"\n")
        f.write("Accept: "+request.accept+"\n")
        f.write("Accept-Language: "+request.accept_lang+"\n")
        f.write("Origin: "+request.origin+"\n")
        f.write("Connection: "+request.connection+"\n")
    
def write_preflight_http_check(request:preflight_request):
    with open("http_request.txt", "a") as f:
        f.write(request.method+" "+request.req_url+" "+request.version+"\n")
        f.write("Host: "+request.host+"\n")
        f.write("Accept: "+request.accept+"\n")
        f.write("Accept-Language: "+request.accept_lang+"\n")
        f.write("Accept-Encoding: "+request.accept_encoding+"\n")
        f.write("Connection: "+request.connection+"\n")
        f.write("Origin: "+request.origin+"\n")
        f.write("Access Control Request Method: "+request.access_control_request_method+"\n")
        f.write("Access Control Request Header: "+request.access_control_request_header+"\n")
        f.write("\n")

def make_obj(method, body):
    request = web_client(method, 
                input("Enter resource path: "), "HTTP/1.1", 
                input("Enter hostname(Domain): "), "Mozilla/5.0", len(body),
                input("Enter accepted MIME: "), "en_US, en:q=0.9", input("Enter origin: "),
                "keep_alive", body)
    return request

def make_obj_OPTIONS(method):
    request = preflight_request(method, 
                input("Enter resource path: "), "HTTP/1.1",
                input("Enter hostname(Domain): "), 
                input("Enter accepted MIME: "), "en_US, en:q=0.9",
                input("Enter encodings: "), "keep_alive",
                input("Enter origin: "), input("Enter CORS Method to be sent: "),
                input("Enter CORS Headers to be sent: "))

def add_blank():
    with open("http_request.txt", "a") as f:
        f.write("\n")

def main():
    print("WELCOME TO THE INTERNET, Opt for a request type(GET, POST, PUT, OPTIONS, DELETE, HEAD)")
    method = input()
    if(method=="GET"):
        get_request = make_obj(method, "")
        write_http_mssg(get_request)
        add_blank()
    elif(method=="PUT"):
        body = input("Enter the body:")
        put_request = make_obj(method, body)
        write_http_mssg(put_request)
        with open("http_request.txt", "a") as f:
            f.write("Content-Length: "+put_request.content_lenght+"\n")
            f.write("\n")
            f.write(put_request.body)
    elif(method=="HEAD"):
        head_request = make_obj(method, "")
        write_http_mssg(head_request)
        add_blank()
    elif(method=="DELETE"):
        del_request = make_obj(method, "")
        write_http_mssg(del_request)
        add_blank()
    elif(method=="OPTIONS"):
        option_request = make_obj_OPTIONS(method)
        write_preflight_http_check(option_request)

if __name__ == "__main__":
    main()
