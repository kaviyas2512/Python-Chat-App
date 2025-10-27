import socket
import threading
from datetime import datetime

HOST = '127.0.0.1'
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []
nicknames = []

print(f"✅ Server running on {HOST}:{PORT}")

def log_message(message):
    with open("chat_logs.txt", "a") as f:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{timestamp}] {message}\n")

def broadcast(message):
    for client in clients:
        client.send(message.encode('utf-8'))
    log_message(message)

def handle_client(client):
    while True:
        try:
            msg = client.recv(1024).decode('utf-8')
            broadcast(msg)
        except:
            index = clients.index(client)
            client.close()
            nickname = nicknames[index]
            clients.remove(client)
            nicknames.remove(nickname)
            leave_msg = f"❌ {nickname} left the chat."
            broadcast(leave_msg)
            break

def receive_connections():
    while True:
        client, address = server.accept()
        print(f"🔗 Connected with {address}")

        client.send("NICK".encode('utf-8'))
        nickname = client.recv(1024).decode('utf-8')

        nicknames.append(nickname)
        clients.append(client)

        join_msg = f"✅ {nickname} joined the chat!"
        broadcast(join_msg)
        print(join_msg)
        client.send("📢 Connected to the server!".encode('utf-8'))

        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

receive_connections()