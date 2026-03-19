from socket import *
from threading import *

server_socket = socket(AF_INET, SOCK_STREAM)
server_socket.bind(('localhost', 8080))

server_socket.listen()
print("Server running... probably")

clients = []

def broadcast(message):
    for client in clients:
        try:
            client.send(f"{message}".encode())
        except:
            pass

def handle_client(client_socket):
    nickname = client_socket.recv(1024).decode().strip()
    broadcast("{nickname} joined, yay!")

    while True:
        try:
            message = client_socket.recv(1024).decode().strip()
            broadcast(f"{nickname}: {message}")
        except:
            clients.remove(client_socket)
            broadcast(f"{nickname} left, awww :(")
            client_socket.close()
            break

while True:
    client_socket, client_IP = server_socket.accept()
    clients.append(client_socket)
    Thread(target=handle_client, args=(client_socket,),daemon=True).start()