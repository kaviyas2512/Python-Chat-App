import socket
import threading
import tkinter as tk
from tkinter import scrolledtext, messagebox

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 5000))  

nickname = input("Enter your nickname: ")

window = tk.Tk()
window.title(f"LAN Chat - {nickname}")
window.geometry("400x500")

chat_label = tk.Label(window, text="Chat Window", font=("Arial", 14))
chat_label.pack(pady=5)

chat_area = scrolledtext.ScrolledText(window, wrap=tk.WORD, state='disabled')
chat_area.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

msg_label = tk.Label(window, text="Type your message:", font=("Arial", 12))
msg_label.pack(pady=5)

msg_entry = tk.Entry(window, font=("Arial", 12))
msg_entry.pack(padx=10, pady=5, fill=tk.X)

def receive_messages():
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            if message == 'NICK':
                client.send(nickname.encode('utf-8'))
            else:
                chat_area.config(state='normal')
                chat_area.insert(tk.END, message + '\n')
                chat_area.yview(tk.END)
                chat_area.config(state='disabled')
        except:
            messagebox.showerror("Error", "Connection lost!")
            client.close()
            break

def send_message():
    message = msg_entry.get()
    if message.strip() == "":
        return
    if message.lower() == "/exit":
        client.close()
        window.destroy()
        return
    client.send(f"{nickname}: {message}".encode('utf-8'))
    msg_entry.delete(0, tk.END)

send_button = tk.Button(window, text="Send", command=send_message, font=("Arial", 12))
send_button.pack(pady=5)

receive_thread = threading.Thread(target=receive_messages, daemon=True)
receive_thread.start()

window.protocol("WM_DELETE_WINDOW", lambda: [client.close(), window.destroy()])
window.mainloop()