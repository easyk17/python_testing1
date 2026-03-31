from udp_client import UDPClient

print("Application Started")

client = UDPClient()
client._sum(value2=20)
client.start()

print("Client Started")

# Wait for user to close app
input("Press ENTER to exit...\n")

client.stop()

