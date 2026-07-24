import socket
import threading

HOST = "0.0.0.0"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []
names = {}


def broadcast(message, sender=None):
    for client in clients[:]:
        if client != sender:
            try:
                client.send(message)
            except:
                if client in clients:
                    clients.remove(client)

                if client in names:
                    del names[client]

                client.close()


def handle_client(client):
    while True:
        try:
            message = client.recv(1024)

            if not message:
                break

            name = names.get(client, "Unknown")
            text = message.decode()

            full_message = f"{name}: {text}"

            print(full_message)

            broadcast(full_message.encode(), client)

        except:
            break

    if client in names:
        name = names[client]

        print(f"{name} left the chat.")

        broadcast(f"{name} left the chat.".encode(), client)

        del names[client]

    if client in clients:
        clients.remove(client)

    client.close()


print(f"Server is listening on port {PORT}")

while True:
    client, address = server.accept()

    print(f"{address} connected")

    name = client.recv(1024).decode()

    clients.append(client)
    names[client] = name

    print(f"{name} joined the chat.")

    broadcast(f"{name} joined the chat.".encode(), client)

    thread = threading.Thread(
        target=handle_client,
        args=(client,),
        daemon=True
    )

    thread.start()