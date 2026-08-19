from HTTP_client import HTTPRequest
import HTTP_client
import socket
import sys

def validatePreflight(preflightRequest:HTTPRequest, responseHeaderDict:dict)->bool:
    flag = False
    if responseHeaderDict["Access-Control-Allow-Origin"] == preflightRequest.headers["Origin"]:
        if responseHeaderDict["Access-Control-Allow-Methods"] == preflightRequest.headers["Access-Control-Request-Method"]:
            if responseHeaderDict["Access-Control-Allow-Headers"] == preflightRequest.headers["Access-Control-Request-Headers"]:
                flag = True
    return flag

def send(client:socket, endpoint:bytes, responseData:bytes):
    request, preflightRequest = HTTP_client.build()
    requestHeaders, preflightHeaders = HTTP_client.serialize(
        request=request, 
        preflight_request=preflightRequest
    )
    if preflightRequest is not None:
        client.sendall(preflightHeaders+endpoint)
        responseHeaderDict, responseStatusCode, responseBody = receiveAndProcess(
            responseData=responseData,
            endpoint=endpoint,
            client=client
        )
        if validatePreflight(preflightRequest=preflightRequest, responseHeaderDict=responseHeaderDict):
            if request.body is not None:
                client.sendall(requestHeaders+request.body+endpoint)
            else:
                client.sendall(requestHeaders+endpoint)
        else:
            sys.exit("Preflight Request Failed, Request cannot be completed")
    else:
        if request.body is not None:
            client.sendall(requestHeaders+request.body+endpoint)
        else:
            client.sendall(requestHeaders+endpoint)

def receiveAndProcess(responseData:bytes, endpoint:bytes, client:socket):
    return HTTP_client.receiveResponse(
        responseData=responseData, 
        endpoint=endpoint, 
        client=client
    )

def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(("localhost", 8081)) #configure according to need, set localhost for testing
    request = HTTPRequest()
    endpoint = b"\x00\xF1\xAB\x9B"
    responseData = b""
    send(client=client, endpoint=endpoint, responseData=responseData)
    _, _, _ = receiveAndProcess(responseData=responseData, endpoint=endpoint, client=client)
    client.close()


if __name__=="__main__":
    main()
