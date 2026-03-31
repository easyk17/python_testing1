import socket 
import threading

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind(("localhost", 12100))
client_address = None

print("Server chal raha hai port 12100 pe....")

def receive():
    global client_address
    while True:
        data, addres = server.recvfrom(1024)
        client_address = client_address
        print("Message aaya: ", data.decode())

def send():
    while True:
        msg = input()
        if client_address:
            server.sendto(msg.encode(), client_address) 
threading.Thread(target=receive, daemon=True).start()
send()