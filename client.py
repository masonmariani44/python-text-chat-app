import socket
import threading

#HOST = "192.168.0.92"
HOST = "localhost"
PORT = 7777
USERNAME = "Default"


def recv_from_server(conn):
    print("recv_from_server")
    while True:
        #print("\033[A                             \033[A")
        print("\n", conn.recv(1024).decode("utf-8"))

def send_to_server(conn):
    print("send_to_server")
    while True:
        #print("\033[A                             \033[A")
        msg = input("\>: ")
        if msg:
            conn.sendall(msg.encode("utf-8"))



usr_input = input("Enter your username: ")
if usr_input:
    USERNAME = usr_input


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as conn:
    conn.connect((HOST, PORT))
    
    conn.sendall(USERNAME.encode("utf-8"))
    
    recv_thread = threading.Thread(target=recv_from_server, args=(conn,))
    send_thread = threading.Thread(target=send_to_server,   args=(conn,))
    recv_thread.start()
    send_thread.start()
    
    recv_thread.join()
    send_thread.join()
    
    
    """
    recv_thread = None
    send_thread = None
    
    while True:
        
        if not recv_thread:
            print("Creating recv_thread (Client)")
            
        
        if not send_thread:
            print("Creating send_thread (Client)")
            
    """


#print("Recieved message from server:", repr(data))