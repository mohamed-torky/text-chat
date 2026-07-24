import socket
import threading

HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

name = input("Enter your name: ")
client.send(name.encode())


def receive():
    while True:
        try:
            message = client.recv(1024).decode()
            print("\n" + message)
        except:
            print("\nDisconnected from server.")
            client.close()
            break


def write():
    while True:
        try:
            message = input()

            if message.lower() == "exit":
                print("Leaving chat...")
                client.close()
                break

            if message.strip():
                client.send(message.encode())

        except EOFError:
            break

        except:
            break


receive_thread = threading.Thread(target=receive, daemon=True)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()

write_thread.join()