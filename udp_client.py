import socket
import threading    

class UDPClient:
    def __init__(self, host="localhost", target_port=12100):
        self.client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.target = (host, target_port)
        self.running = True

    def _sum(self,value1 =3,value2 = 5):
        print(value1 + value2) 

    def receive(self):
        while self.running:
            try:
                data, address = self.client.recvfrom(1024)
                print("\nMessage aaya:", data.decode(), address)
            except:
                break

    def send(self):
        while self.running:
            try:
                msg = input()
                if msg.lower() == "exit":
                    self.stop()
                    break
                self.client.sendto(msg.encode(), self.target)
            except:
                break

    def start(self):
        self.recv_thread = threading.Thread(target=self.receive,name="receiveThread", daemon=True)
        self.send_thread = threading.Thread(target=self.send, daemon=True)

        self.recv_thread.start()
        self.send_thread.start()

    def stop(self):
        self.running = False
        try:
            self.client.close()
        except:
            pass
        print("Client stopped and socket closed")