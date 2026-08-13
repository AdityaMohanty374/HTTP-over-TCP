import socket
import HTTP_Server

#logic for receiving request
def receive():

    return HTTP_Server.receiveRequest(
        requestData=requestData, 
        endpoint=endpoint, 
        client=client
        )

#logic to send request
def processAndSend(requestHeadersDict, requestMethod, requestTarget, requestVersion, badRequest, requestBody):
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
        client.sendall(responseHeaders+response.body)
    else:
        client.sendall(responseHeaders)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 8080))
print("Waiting for connection...")
server.listen(1)
endpoint = b"\x00\xF1\xAB\x9B"
client, address = server.accept()
print("Connected by: ", address)
requestData = b""

requestHeadersDict, requestMethod, requestTarget, requestVersion, badRequest, requestBody = receive()
processAndSend(requestHeadersDict, requestMethod, requestTarget, requestVersion, badRequest, requestBody)

client.close()
server.close()
