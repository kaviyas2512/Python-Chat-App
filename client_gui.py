import socket
import threading
import tkinter as tk
from tkinter import scrolledtext, messagebox
from datetime import datetime

nickname = input("Enter your nickname: ")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 5000))

window = tk.Tk()
window.title(f"LAN Chat - {nickname}")
window.geometry("420x500")

chat_area = scrolledtext.ScrolledText(window, wrap=tk.WORD, state='disabled')
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

msg_entry = tk.Entry(window, font=("Arial", 12))
msg_entry.pack(padx=10, pady=10, fill=tk.X)

def display_message(message):
    chat_area.config(state='normal')
    current_time = datetime.now().strftime("%H:%M:%S")
    chat_area.insert(tk.END, f"[{current_time}] {message}\n")
    chat_area.yview(tk.END)
    chat_area.config(state='disabled')

def receive_messages():
    while True:
        try:
            msg = client.recv(1024).decode('utf-8')
            if msg == 'NICK':
                client.send(nickname.encode('utf-8'))
            else:
                display_message(msg)
        except:
            messagebox.showerror("Error", "Connection lost!")
            client.close()
            break

def send_message():
    message = msg_entry.get()
    if not message.strip():
        return
    if message.lower() == "/exit":
        client.close()
        window.destroy()
        return
    full_message = f"{nickname}: {message}"
    client.send(full_message.encode('utf-8'))
    msg_entry.delete(0, tk.END)

send_button = tk.Button(window, text="Send", command=send_message, font=("Arial", 12))
send_button.pack(pady=5)

threading.Thread(target=receive_messages, daemon=True).start()

window.protocol("WM_DELETE_WINDOW", lambda: [client.close(), window.destroy()])
window.mainloop()