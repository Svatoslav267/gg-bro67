from socket import *
from threading import Thread
import time

def connect():
    try:
        host = input("Enter host: ")
        port = int(input("Enter port: "))
        sock = socket(AF_INET, SOCK_STREAM)
        sock.connect((host, port))
        name = input("Enter name: ")
        sock.send(name.encode())
        return sock
    except:
        print("Connection failed :(")

client_socket = connect()

def send_message():
    while True:
        msg = input( )
        if msg.lower() == "exit":
            client_socket.close()
            break
        client_socket.send(msg.encode())
        Thread(target=send_message, daemon=True).start()

    while True:
        try:
            message = client_socket.recv(1024).decode().strip()
            if message:
                print(message)
            else:
                break
        except:
            print("Disconnected")
            break



