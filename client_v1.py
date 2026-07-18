class web_client:
    def __init__(self, method, req_url, version, host, user_agent, accept, accept_lang, connection):
        self.method = method
        self.req_url = req_url
        self.version = version
        self.host = host
        self.user_agent = user_agent
        self.accept = accept
        self.accept_lang = accept_lang
        self.connection = connection

def main():
    print("WELCOME TO THE INTERNET, Opt for a request type(GET, POST, PUT, OPTIONS, DELETE, HEAD)")
    if(input()=="GET"):
        req1 = web_client("GET", 
                           input("Enter resource path: "), "HTTP/1.1", 
                           input("Enter hostname(Domain): "), "Mozilla/5.0", 
                           input("Enter accepted MIME: "), "en_US, en:q=0.9",
                           "keep_alive")
        with open("http_get_request.txt", "a") as f:
            f.write(req1.method+" "+req1.req_url+" "+req1.version+"\n")
            f.write("Host: "+req1.host+"\n")
            f.write("User-Agent: "+req1.user_agent+"\n")
            f.write("Accept: "+req1.accept+"\n")
            f.write("Accept-Language: "+req1.accept_lang+"\n")
            f.write("Connection: "+req1.connection+"\n")
    

if __name__ == "__main__":
    main()
