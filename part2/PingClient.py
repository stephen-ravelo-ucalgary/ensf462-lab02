from socket import *
import time

serverName = "localhost"
serverPort = 12000
clientSocket = socket(AF_INET, SOCK_DGRAM)

initialTime = time.time()

rttList = []
for i in range(1,11):
    startTime = time.time() - initialTime
    message = f"Ping {i} {startTime:.6f}s" 
    clientSocket.sendto(message.encode(), (serverName, serverPort))
    try:
        clientSocket.settimeout(1)
        modifiedMessage, serverAddess = clientSocket.recvfrom(2048)
        endTime = time.time() - initialTime
        time.sleep(1)
        print(modifiedMessage.decode())
        rtt = endTime - startTime
        rttList.append(rtt)
        print(f"RTT: {rtt:.6f}s\n")
    except TimeoutError:
        print("Request timed out\n")

print(f"Min: {min(rttList):.6f}s")
print(f"Max: {max(rttList):.6f}s")
print(f"Avg: {sum(rttList) / len(rttList):.6f}s")
print(f"Pack loss rate: {(1 - len(rttList) / 10) * 100:.0f}%")

clientSocket.close()