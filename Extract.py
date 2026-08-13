
def request(request_headers:str)->tuple[dict,str, str, str, bool]:
    flag = False
    try:
        lines = request_headers.split("\r\n")
        request_method, request_target, request_version = lines[0].split(" ")
        request_headers_dict = {}
        for line in lines[1:]:
            key = line.split(": ", 1)[0]
            value = line.split(": ", 1)[1]
            request_headers_dict[key] = value
    except:
        flag=True
        raise SyntaxError("Request Parsing Error: Bad Request")

    print("Method: ", request_method)
    print("Target: ", request_target)
    print("Version: ", request_version)
    print(request_headers_dict)
    return request_headers_dict,request_method, request_target, request_version, flag

def response(response_headers:str)->tuple[dict, str]:
    try:
        lines = response_headers.split("\r\n")
        response_ver, response_status_code, response_rp = lines[0].split(" ", 2)
        response_headers_dict = {}
        for line in lines[1:]:
            key = line.split(": ", 1)[0]
            value = line.split(": ", 1)[1]
            response_headers_dict[key] = value
    except:
        raise SyntaxError("Response Parsing Error: Bad Response")


    print(response_ver+" "+response_status_code+" "+response_rp)
    print(response_headers_dict)
    return response_headers_dict, response_status_code