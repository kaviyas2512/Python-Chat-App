import socket
import threading
from datetime import datetime

nickname = input("Enter your nickname: ")
is_muted = False 

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 5000))

def receive():
    global is_muted
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            if message == 'NICK':
                client.send(nickname.encode('utf-8'))
            else:
                if not is_muted:
                    current_time = datetime.now().strftime("%H:%M:%S")
                    print(f"[{current_time}] {message}")
        except:
            print("❌ Connection lost!")
            client.close()
            break

def write():
    global is_muted
    while True:
        msg = input('')
        if msg.lower() == "/exit":
            print("👋 You left the chat.")
            client.close()
            break
        elif msg.lower() == "/mute":
            is_muted = not is_muted
            state = "ON" if is_muted else "OFF"
            print(f"🔇 Mute toggled {state}")
        else:
            client.send(f"{nickname}: {msg}".encode('utf-8'))

receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()