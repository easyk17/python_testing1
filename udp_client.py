import socket
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client.bind(("localhost", 12101))

def receive():
    while True:
        data, address = client.recvfrom(1024)
        print("Message aaya: ", data.decode())

def send():
    while True:
        msg = input()
        client.sendto(msg.encode(), ("localhost", 12100))

threading.Thread(target=receive, daemon=True).start()
send()