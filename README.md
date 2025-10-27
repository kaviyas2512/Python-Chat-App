## Python LAN Chat App

    - A real-time LAN-based chat application built using Python, Tkinter, Socket, and Threading.It allows multiple clients to connect to a single local server and exchange messages instantly — similar to a mini WhatsApp running on your local network

## Features

    ✅ Real-time text messaging between multiple users  
    ✅ Server stores chat logs (chat_logs.txt)  
    ✅ Modern Tkinter GUI with clean layout  
    ✅ Desktop notifications for new messages (using plyer)  
    ✅ Easy to run — no internet required, works on local network  
    ✅ Organized client-server architecture  

## Technologies Used

    - Component : Technology 
    - Programming Language : Python 3 
    - GUI Library : Tkinter 
    - Networking : Socket, Threading 
    - Notifications : Plyer 
    - Report Generation : ReportLab 

## Project Structure

    PYTHON PROJECT 
    |
    client
      clint_final_ui.py
      client_gui.py
      client_morden_ui.py
      clint.py
      gui.py
      multi_client_client.py
      single_client_client.py
    server
      server_final.py
      multi_client_server.py
      chat_log.txt
      single_client_server.py
    README.md

## How to Run

    In bash
        cd server
    python server_final.py
        server wil start on , it will display logs of clients joining\leaving
    Another bash 
        cd client
    python client_final_ui.py
        enter your nickname , start chatting with other users connected to the same network.