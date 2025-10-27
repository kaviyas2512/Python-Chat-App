import socket
import threading
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from plyer import notification

HOST = "127.0.0.1"
PORT = 5000
client = None
nickname = None
muted = False

def open_login_window():
    global login_window, name_entry
    login_window = tk.Tk()
    tk.Label(login_window, text="Enter your name:").pack()
    name_entry = tk.Entry(login_window)
    name_entry.pack()
    tk.Button(login_window, text="Connect", command=connect_to_server).pack()
    login_window.mainloop()

def connect_to_server():
    global client,nickname
    nickname=name_entry.get().strip()
    if nickname == "":
        messagebox.showwarning("Name Required", "Please enter your nickname.")
        return
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((HOST, PORT))
        client.send(nickname.encode("utf-8"))
    except:
        messagebox.showerror("Error", "Unable to connect to server.")
        return   

    login_window.destroy()
    open_chat_ui()

def receive_messages():
    global muted
    while True:
        try:
            msg = client.recv(1024).decode("utf-8")
            if not msg:
                break

            if not muted:
                if msg.startswith(f"{nickname}:"):
                    add_message(msg, "right")
                else:
                    add_message(msg, "left")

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
        return
    elif msg == "/mute":
        muted = True
        add_system_message("You are muted 🔇")
        return
    elif msg == "/unmute":
        muted = False
        add_system_message("You are unmuted 🔊")
        return

    message = f"{nickname}: {msg}"
    client.send(message.encode("utf-8"))
    msg_entry.delete(0, tk.END)

def add_message(msg, align="left"):
    """Show chat bubble with timestamp."""
    time_now = datetime.now().strftime("%I:%M %p")
    frame = tk.Frame(chat_frame, bg="#222831", pady=2)
    if align == "right":
        bubble = tk.Label(
            frame,
            text=f"{msg}\n{time_now}",
            bg="#00ADB5",
            fg="white",
            font=("Segoe UI", 10),
            padx=10,
            pady=5,
            wraplength=300,
            justify="right"
        )
        bubble.pack(anchor="e", padx=5, pady=2)
    else:
        bubble = tk.Label(
            frame,
            text=f"{msg}\n{time_now}",
            bg="#393E46",
            fg="white",
            font=("Segoe UI", 10),
            padx=10,
            pady=5,
            wraplength=300,
            justify="left"
        )
        bubble.pack(anchor="w", padx=5, pady=2)

    frame.pack(fill="x", pady=2)
    canvas.update_idletasks()
    canvas.yview_moveto(1)

def add_system_message(msg):
    frame = tk.Frame(chat_frame, bg="#222831")
    label = tk.Label(
        frame,
        text=f"[System] {msg}",
        bg="#393E46",
        fg="#FFD369",
        font=("Segoe UI", 9, "italic"),
        padx=10,
        pady=3,
    )
    label.pack(anchor="center", pady=2)
    frame.pack(fill="x")

def open_chat_ui():
    global root, msg_entry, canvas, chat_frame

    root = tk.Tk()
    root.title(f"SyncChat - {nickname}")
    root.geometry("500x550")
    root.configure(bg="#222831")

    main_frame = tk.Frame(root, bg="#222831")
    main_frame.pack(expand=True, fill="both", padx=10, pady=10)

    canvas = tk.Canvas(main_frame, bg="#222831", highlightthickness=0)
    scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)

    chat_frame = tk.Frame(canvas, bg="#222831")
    chat_window = canvas.create_window((0, 0), window=chat_frame, anchor="nw")

    def on_frame_config(event):
        canvas.configure(scrollregion=canvas.bbox("all"))
    chat_frame.bind("<Configure>", on_frame_config)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    bottom = tk.Frame(root, bg="#222831")
    bottom.pack(fill="x", padx=10, pady=10)

    msg_entry = ttk.Entry(bottom, font=("Segoe UI", 11))
    msg_entry.pack(side="left", fill="x", expand=True, padx=(0, 5))
    msg_entry.bind("<Return>", send_message)

    send_btn = ttk.Button(bottom, text="Send", command=send_message)
    send_btn.pack(side="right")

    threading.Thread(target=receive_messages, daemon=True).start()

    root.protocol("WM_DELETE_WINDOW", lambda: send_message("/exit"))
    root.mainloop()

    login_window = tk.Tk()
    login_window.title("SyncChat Login")
    login_window.geometry("350x200")
    login_window.configure(bg="#222831")
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("TButton", font=("Segoe UI", 11, "bold"), padding=6, background="#00ADB5", foreground="white") 
    style.map("TButton", background=[("active", "#00CED1")])
    style.configure("TLabel", background="#222831", foreground="white", font=("Segoe UI", 11))

    ttk.Label(login_window, text="Enter your nickname:", style="TLabel").pack(pady=20)   
    name_entry = ttk.Entry(login_window, font=("Segoe UI", 11))
    name_entry.pack(pady=10, padx=20, fill=tk.X)
    join_btn = ttk.Button(login_window, text="Join Chat 💬", command=connect_to_server)
    join_btn.pack(pady=15)

    login_window.mainloop()