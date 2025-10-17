#import socket module
from socket import *

serverSocket = socket(AF_INET, SOCK_STREAM)
#Prepare a sever socket
serverPort = 12000
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('localhost',serverPort))
serverSocket.listen(1)

while True:
    #Establish the connection
    print('Ready to serve...')
    connectionSocket, addr =  serverSocket.accept()
    try:
        message = connectionSocket.recv(1024).decode()
        filename = message.split()[1]
        f = open(filename[1:])

        outputdata = f.readlines()
        contentlength = len(outputdata)

        #Send one HTTP header line into socket
        response = (
            "HTTP/1.1 200 OK\r\n"
            "Connection: close"
            f"Content-Length: {contentlength}\r\n"
            "Content-Type: text/html\r\n"
        )
        connectionSocket.send(response.encode())

        #Send the content of the requested file to the client
        for i in range(0, len(outputdata)):
            connectionSocket.send(outputdata[i].encode())
        connectionSocket.send("\r\n".encode())
        connectionSocket.close()
    except IOError:
        #Send response message for file not found
        connectionSocket.send("404 Not Found\n".encode())
        #Close client socket
        connectionSocket.close()

serverSocket.close()

