import socket
address = 'localhost', 8000
mrsocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

def server_bind():
    mrsocket.bind(address)
    print("Socket binded!")

def server_listen():
    mrsocket.listen()
    print("Socket listening!")

def server_accept():
    online = True
    conn, addr = mrsocket.accept()
    print(f"Connection from {addr}")
    conn.sendall(b"Weclome to nilrc!")
    while online == True:
        data = conn.recv(1024)
        print(data.decode())
        conn.sendall(b"Echo: " + data)
        if data.decode() == "shutdown":
            online = False
    conn.close()

server_bind()
server_listen()
server_accept()
