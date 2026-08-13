from HTTP_client import HTTPRequest
import HTTP_client
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 8080))
request = HTTPRequest()
endpoint = b"\x00\xF1\xAB\x9B"
response_data = b""

#logic for sending request
request, preflight_request = HTTP_client.build()
request_headers, preflight_headers = HTTP_client.serialize(
    request=request, 
    preflight_request=preflight_request
    )

if preflight_request is None:
    client.sendall(request_headers)
    if request.body is not None: 
        client.sendall(request.body)
    client.sendall(endpoint)
    #logic to receive response
    responseHeaderDict, responseStatusCode, responseBody = HTTP_client.receiveResponse(
        responseData=response_data, 
        endpoint=endpoint, 
        client=client)
else:
    #send preflight request
    client.sendall(preflight_headers)
    client.sendall(endpoint)
    #logic to receive preflight response
    responseHeaderDict, responseStatusCode, responseBody = HTTP_client.receiveResponse(
        responseData=response_data, 
        endpoint=endpoint, 
        client=client)
    #check for preflight success
    if responseHeaderDict["Access-Control-Allow-Origin"] == request.headers["Origin"]:
        if len(responseHeaderDict["Access-Control-Allow-Methods"])<=7:
            allowedHeaders = {
                responseHeaderDict["Access-Control-Allow-Headers"].lower().strip()
            }
            requestedHeaders = {
                header.lower().strip()
                for header in preflight_request.headers["Access-Control-Request-Headers"].split(", ")
            }
            print(allowedHeaders, requestedHeaders)
            if requestedHeaders.issubset(allowedHeaders):
                #preflight success, send org request
                client.sendall(request_headers)
                if request.body is not None: 
                    client.sendall(request.body)
                client.sendall(endpoint)
                #logic to receive response
                responseHeaderDict, responseStatusCode, responseBody = HTTP_client.receiveResponse(
                    responseData=response_data, 
                    endpoint=endpoint, 
                    client=client)
            else: 
                print("Preflight Failed-1")
        else: 
            print("Preflight Failed-2")
    else:
        print("Preflight Failed-3")



client.close()
