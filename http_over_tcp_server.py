import socket
import HTTP_Server

#logic for receiving request
def receive(requestData:bytes, endpoint:bytes, client:socket):
    return HTTP_Server.receiveRequest(
        requestData=requestData, 
        endpoint=endpoint, 
        client=client
        )

#logic to send request
def processAndSend(requestHeadersDict, requestMethod, requestTarget, requestVersion, badRequest, requestBody, client:socket, endpoint:bytes):
    response = HTTP_Server.build(
                requestVersion=requestVersion, 
                requestMethod=requestMethod, 
                requestTarget=requestTarget, 
                badRequest=badRequest, 
                requestHeadersDict=requestHeadersDict, 
                requestBody=requestBody
                )
    responseHeaders = HTTP_Server.serialize(response= response)
    if response.body!=None:
        client.sendall(responseHeaders+response.body+endpoint)
    else:
        client.sendall(responseHeaders+endpoint)

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("localhost", 8081)) #configure according to need, set localhost for testing
    print("Waiting for connection...")
    server.listen(1)
    endpoint = b"\x00\xF1\xAB\x9B"
    client, address = server.accept()
    print("Connected by: ", address)
    requestData = b""

    requestHeadersDict, requestMethod, requestTarget, requestVersion, badRequest, requestBody = receive(
        requestData=requestData, 
        endpoint=endpoint, 
        client=client
    )
    processAndSend(
        requestHeadersDict, 
        requestMethod, 
        requestTarget, 
        requestVersion, 
        badRequest, 
        requestBody, 
        client, 
        endpoint
    ) 
    if requestMethod == "OPTIONS":
        requestHeadersDict, requestMethod, requestTarget, requestVersion, badRequest, requestBody = receive(
            requestData=requestData, 
            endpoint=endpoint, 
            client=client
        )
        processAndSend(
            requestHeadersDict, 
            requestMethod, 
            requestTarget, 
            requestVersion, 
            badRequest, 
            requestBody, 
            client, 
            endpoint
        )
    client.close()
    server.close()


if __name__=="__main__":
    main()
