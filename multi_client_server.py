import socket
import threading

HOST = '127.0.0.1'
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []      
nicknames = []    

print(f"✅ Server started on {HOST}:{PORT} and waiting for connections...")

def broadcast(message):
    for client in clients:
        client.send(message)

def handle_client(client):
    while True:
        try:
            message = client.recv(1024)
            broadcast(message)
        except:
            index = clients.index(client)
            clients.remove(client)
            client.close()
            nickname = nicknames[index]
            broadcast(f"❌ {nickname} left the chat.".encode('utf-8'))
            nicknames.remove(nickname)
            break

def receive_connections():
    while True:
        client, address = server.accept()
        print(f"🔗 Connected with {address}")

        client.send("NICK".encode('utf-8'))
        nickname = client.recv(1024).decode('utf-8')
        nicknames.append(nickname)
        clients.append(client)

        print(f"🧑 {nickname} joined the chat!")
        broadcast(f"✅ {nickname} joined the chat!".encode('utf-8'))
        client.send("📢 Connected to the server!".encode('utf-8'))

        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

receive_connections()