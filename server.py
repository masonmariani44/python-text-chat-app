import socket
import threading

# https://stackoverflow.com/questions/36060346/creating-a-simple-chat-application-in-python-sockets

HOST = ""
PORT = 7777


client_list = []


def accept_client(conn, addr):
    print("Connected to client:", addr)
    username = conn.recv(1024).decode("utf-8")
    client_list.append((conn, addr, username))
    recv_thread = threading.Thread(target=recv_from_client, args=(conn, username))
    recv_thread.start()



def handle_connection():
    print(s)
    while True:
        conn, addr = s.accept()
        new_client_thread = threading.Thread(target=accept_client, args=(conn, addr))
        new_client_thread.start()
        



    


def recv_from_client(conn, username):
    while True:
        data = conn.recv(1024).decode("utf-8")
        send_data = (username + ": " + data).encode("utf-8")
        if data:
            for client in client_list:
                if client[0] != conn:
                    send_thread = threading.Thread(target=send_to_client, args=(client[0], send_data))
                    send_thread.start()
                    


def send_to_client(conn, msg):
    #print("\033[A                             \033[A")
    conn.sendall(msg)


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen(1)
    
    print("Starting to listen...")
    listen_thread = threading.Thread(target=handle_connection)
    listen_thread.start()
    
    listen_thread.join()
    
    """
    
    with conn:
        print("Connection made by:", addr)
        
        recv_thread = None
        send_thread = None
        
        while True:
            
            if not recv_thread:
                print("Creating recv_thread (Server)")
                recv_thread = threading.Thread(target=recv_from_client, args=(conn,))
            if not send_thread:
                print("Creating send_thread (Server)")
                send_thread = threading.Thread(target=send_to_client, args=(conn,))
    """