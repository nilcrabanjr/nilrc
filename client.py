import socket
import time
address = 'localhost', 8000
mrsocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

def client_connect(username):
    mrsocket.connect(address)
    data = mrsocket.recv(1024)
    print(data.decode())
    client_send(f"{username} joined the chat!")

def client_send(msg):
    mrsocket.sendall(msg.encode())

def client_chat():
    username = input("Enter username: ")
    client_connect(username)
    online = True
    while online == True:
        msg = input("")
        if msg == "shutdown":
            client_send(msg)
            mrsocket.close()
        else:
            wrapped_msg = f"{username}: {msg}"
            client_send(wrapped_msg)
            try:
                data = mrsocket.recv(1024)
                if not data:  # empty means server closed
                    print("Server has closed the connection.")
                    online = False
                else:
                    pass
            except ConnectionResetError:
                print("Server closed unexpectedly.")
                online = False

client_chat()
