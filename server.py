import socket
import threading
from datetime import datetime

HOST = "127.0.0.1"
PORT = 5555

clients = []
usernames = []


# Send message to all connected clients
def broadcast(message, sender_client=None):
    for client in clients:
        if client != sender_client:
            try:
                client.send(message.encode())
            except:
                remove_client(client)


# Remove disconnected client
def remove_client(client):
    if client in clients:
        index = clients.index(client)
        username = usernames[index]

        clients.remove(client)
        usernames.remove(username)

        try:
            client.close()
        except:
            pass

        current_time = datetime.now().strftime("%H:%M")
        message = f"[{current_time}] {username} disconnected."
        print(message)

        broadcast(message)


# Handle each client
def handle_client(client, address):
    try:
        client.send("USERNAME".encode())
        username = client.recv(1024).decode().strip()

        clients.append(client)
        usernames.append(username)

        print(f"{username} connected from {address}")

        current_time = datetime.now().strftime("%H:%M")
        welcome_message = f"[{current_time}] {username} joined the chat."

        print(welcome_message)
        broadcast(welcome_message, client)

        while True:
            message = client.recv(1024).decode()

            if not message:
                break

            if message.lower() == "exit":
                break

            current_time = datetime.now().strftime("%H:%M")
            formatted_message = f"[{current_time}] {username}: {message}"

            print(formatted_message)
            broadcast(formatted_message, client)

    except:
        pass

    finally:
        remove_client(client)


# Start server
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("=" * 40)
print("       PYTHON CHAT SERVER")
print("=" * 40)
print(f"Server running on {HOST}:{PORT}")
print("Waiting for clients...")
print("Press CTRL+C to stop the server.")
print("=" * 40)


# Accept clients continuously
while True:
    try:
        client, address = server.accept()

        thread = threading.Thread(
            target=handle_client,
            args=(client, address),
            daemon=True
        )

        thread.start()

        print(f"Active clients: {len(clients)}")

    except KeyboardInterrupt:
        print("\nServer shutting down...")
        break

    except Exception as e:
        print(f"Server error: {e}")
        break


server.close()
