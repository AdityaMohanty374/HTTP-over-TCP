from client import GET_PUT_HEAD
from client import DELETE
from client import OPTIONS
import client

def main():
    print("WELCOME TO THE INTERNET, Opt for a request type(GET, POST, PUT, OPTIONS, DELETE, HEAD)")
    method = input()
    if(method.lower()=="get"):
        client.get("")
    elif(method.lower()=="put"):
        body = input("Enter the body:")
        client.put(body)
    elif(method.lower()=="head"):
        client.head("")
    elif(method.lower()=="delete"):
        client.delete()
    elif(method.lower()=="options"):
        client.options()
    elif(method.lower()=="post"):
        path = input("Enter the path to file: ")
        body = client.convert_to_bytes(path)
        client.post(path, body)
    else:
        print("Undefined Method")
if __name__ == "__main__":
    main()