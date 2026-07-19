from client import GET_PUT_HEAD
from client import DELETE
from client import OPTIONS
import client

def main():
    print("WELCOME TO THE INTERNET, Opt for a request type(GET, POST, PUT, OPTIONS, DELETE, HEAD)")
    method = input()
    if(method.lower()=="get"):
        get_request = client.make_obj(method, "")
        client.write_http_mssg(get_request)
        client.add_blank()
    elif(method.lower()=="put"):
        body = input("Enter the body:")
        put_request = client.make_obj(method, body)
        client.write_http_mssg(put_request)
        with open("http_request.txt", "a") as f:
            f.write(f"Content-Length: {put_request.content_lenght}\n")
            f.write("\n")
            f.write(put_request.body)
    elif(method.lower()=="head"):
        head_request = client.make_obj(method, "")
        client.write_http_mssg(head_request)
        client.add_blank()
    elif(method.lower()=="delete"):
        del_request = client.make_obj_DELETE(method)
        client.write_delete_http(del_request)
        client.add_blank()
    elif(method.lower()=="options"):
        option_request = client.make_obj_OPTIONS(method)
        client.write_preflight_http_check(option_request)
    elif(method.lower()=="post"):
        path = input("Enter the path to file: ")
        body = client.convert_to_bytes(path)
        post_request = client.make_obj_POST(method, body)
        client.write_post_http(post_request)
        client.add_blank()
        with open("http_request.txt", "a") as f:
            f.write(path)
if __name__ == "__main__":
    main()