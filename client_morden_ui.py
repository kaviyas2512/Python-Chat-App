import socket
import threading
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
from plyer import notification
from client_final_ui import connect_to_server

HOST = "127.0.0.1"
PORT = 5000
muted = False

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    client.connect((HOST, PORT))
except:
    print("❌ Unable to connect to the server.")
    exit()

def receive_messages():
    global muted
    while True:
        try:
            msg = client.recv(1024).decode("utf-8")
            if not muted:
                chat_area.config(state=tk.NORMAL)
                chat_area.insert(tk.END, msg + "\n")
                chat_area.config(state=tk.DISABLED)
                chat_area.yview(tk.END)
                if not root.focus_displayof():
                    notification.notify(
                        title="New Message 💬",
                        message=msg[:100],
                        timeout=3
                    )
        except:
            break

def send_message(event=None):
    global muted
    msg = msg_entry.get()
    if msg.strip() == "":
        return
    if msg == "/exit":
        client.send(msg.encode("utf-8"))
        client.close()
        root.destroy()
    elif msg == "/mute":
        muted = True
        chat_area.config(state=tk.NORMAL)
        chat_area.insert(tk.END, "[System] You are muted 🔇\n")
        chat_area.config(state=tk.DISABLED)
    elif msg == "/unmute":
        muted = False
        chat_area.config(state=tk.NORMAL)
        chat_area.insert(tk.END, "[System] You are unmuted 🔊\n")
        chat_area.config(state=tk.DISABLED)
    else:
        client.send(msg.encode("utf-8"))
    msg_entry.delete(0, tk.END)

root = tk.Tk()
root.title("SyncChat - Modern LAN Chat 💬")
root.geometry("500x500")
root.configure(bg="#222831")

style = ttk.Style()
style.theme_use("clam")
style.configure("TButton", font=("Segoe UI", 11, "bold"), padding=8, background="#00ADB5", foreground="white")
style.map("TButton", background=[("active", "#00CED1")])
style.configure("TLabel", background="#222831", foreground="white", font=("Segoe UI", 11))
style.configure("TFrame", background="#222831")

frame = ttk.Frame(root, padding=10)
frame.pack(expand=True, fill=tk.BOTH)

chat_area = scrolledtext.ScrolledText(frame, wrap=tk.WORD, state=tk.DISABLED, font=("Consolas", 10))
chat_area.pack(expand=True, fill=tk.BOTH, pady=10)

bottom_frame = ttk.Frame(frame)
bottom_frame.pack(fill=tk.X)

msg_entry = ttk.Entry(bottom_frame, font=("Segoe UI", 11))
msg_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
msg_entry.bind("<Return>", send_message)

send_btn = ttk.Button(bottom_frame, text="Send", command=send_message)
send_btn.pack(side=tk.RIGHT, padx=5)

receive_thread = threading.Thread(target=receive_messages, daemon=True)
receive_thread.start()

root.protocol("WM_DELETE_WINDOW", lambda: send_message("/exit"))
root.mainloop()
login_window = tk.Tk()
login_window.title("SyncChat - Connect")
login_window.geometry("350x200")
login_window.configure(bg="#222831")

style = ttk.Style()
style.theme_use("clam")
style.configure("TButton", font=("Segoe UI", 11, "bold"), padding=6, background="#00ADB5", foreground="white")
style.map("TButton", background=[("active", "#00CED1")])
style.configure("TLabel", background="#222831", foreground="white", font=("Segoe UI", 11))
style.configure("TEntry", font=("Segoe UI", 11))

ttk.Label(login_window, text="Enter your nickname:", style="TLabel").pack(pady=20)
name_entry = ttk.Entry(login_window, font=("Segoe UI", 11))
name_entry.pack(pady=10, padx=20, fill=tk.X)
join_btn = ttk.Button(login_window,text="Join Chat 💬", command=lambda: connect_to_server) 
join_btn.pack(pady=15) 

login_window.mainloop()