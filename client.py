import socket
import threading

HOST = "127.0.0.1"
PORT = 5555

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))


username = input("Enter your username: ")


# Receive messages
def receive():
    while True:
        try:
            message = client.recv(1024).decode()

            if not message:
                print("\nDisconnected from server.")
                break

            if message == "USERNAME":
                client.send(username.encode())
                continue

            print(f"\n{message}")
            print("You: ", end="", flush=True)

        except:
            print("\nDisconnected from server.")
            break


# Start receiving thread
threading.Thread(target=receive, daemon=True).start()


# Send messages
while True:
    try:
        message = input("You: ")

        if message.lower() == "exit":
            client.send("exit".encode())
            print("Closing client...")
            client.close()
            break

        client.send(message.encode())

    except:
        break