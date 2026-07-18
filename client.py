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
        request = web_client("GET", 
                           input("Enter resource path: "), "HTTP/1.1", 
                           input("Enter hostname(Domain): "), "Mozilla/5.0", 
                           input("Enter accepted MIME: "), "en_US, en:q=0.9",
                           "keep_alive")
        with open("http_get_request.txt", "a") as f:
            f.write(request.method+" "+request.req_url+" "+request.version+"\n")
            f.write("Host: "+request.host+"\n")
            f.write("User-Agent: "+request.user_agent+"\n")
            f.write("Accept: "+request.accept+"\n")
            f.write("Accept-Language: "+request.accept_lang+"\n")
            f.write("Connection: "+request.connection+"\n")
    

if __name__ == "__main__":
    main()
