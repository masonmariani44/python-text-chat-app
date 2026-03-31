import sys
import socket
import threading
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLineEdit, QLabel, QScrollArea
from PyQt5 import QtCore, QtGui
from PyQt5.QtGui import * 
from PyQt5.QtCore import Qt

"""

STUFF TO DO / FIX !!!!!

chat messages appear in center of window, start at top left
chat messages dont wrap, they expand window
chat window doesnt scroll it expands window

timestamps for messages

styling the window
    - make the input textbox bigger?
    - color usernames??

later:
    send images???
    


"""




class ChatGUI(QMainWindow):
    def __init__(self):
        
        self.username = "DefaultUser"
        
        
        HOST = 'localhost'        # The remote host
        PORT = 7777              # The same port as used by the server            
        self.conn = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.conn.connect((HOST, PORT))
        print("CONNECTION!", self.conn)
        
        super().__init__()
        
        self.setWindowTitle("Chat App")
        self.setGeometry(100, 100, 500, 500)
        
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        
        
        
        self.scroll_label = ScrollLabel()
        
        
        
        layout = QVBoxLayout()
        
        layout.addWidget(self.scroll_label)
        
        
        #self.chat_label = QLabel()
        #self.chat_label.setWordWrap(True)
        #layout.addWidget(self.chat_label)
        self.scroll_label.setText("Please enter your username: ")
        
        self.message_input = QLineEdit()
        self.message_input.returnPressed.connect(self.get_username)
        self.message_input.setPlaceholderText("Type username here...")
        layout.addWidget(self.message_input)
        
        main_widget.setLayout(layout)
        
        self.chat_history = []
        
        thread_recv = threading.Thread(target=self.recv_from_server, args=(self.conn,))
        thread_recv.start()
        #thread_recv.join()
        

    def send_to_server(self, conn, message):
        conn.sendall(message.encode("utf-8"))

    def recv_from_server(self, conn):
        while True:
            try:
                data = conn.recv(1024)
                if data:
                    self.update_chat(data.decode("utf-8"))
            except:
                    print("Error in recv_from_server()")
                    print(conn)

    def update_chat(self, message):
        self.chat_history.append(message)
        chat_text = "\n".join(self.chat_history)
        self.scroll_label.setText(chat_text)
    
    def send_message(self):
        message = self.message_input.text()
        
        if message.strip() == "":
            return
        
        self.update_chat(self.username + ": " + message)
        
        self.message_input.clear()
        
        thread_send = threading.Thread(target=self.send_to_server, args=(self.conn, message))
        thread_send.start()
        #thread_send.join()
    
    def get_username(self):
        self.username = self.message_input.text()
        self.message_input.clear()
        self.scroll_label.setText("")
        
        self.message_input.returnPressed.disconnect(self.get_username)
        self.message_input.returnPressed.connect(self.send_message)
        self.message_input.setPlaceholderText("Type mesage here...")
        
        thread_send = threading.Thread(target=self.send_to_server, args=(self.conn, self.username))
        thread_send.start()
        




class ScrollLabel(QScrollArea):
    
    def __init__(self):
        
        QScrollArea.__init__(self)

        # making qwidget object
        content = QWidget(self)
        self.setWidget(content)

        # vertical box layout
        lay = QVBoxLayout(content)

        # creating label
        self.label = QLabel(content)

        # setting alignment to the text
        self.label.setAlignment(Qt.AlignLeft | Qt.AlignTop)

        # making label multi-line
        self.label.setWordWrap(True)

        # adding label to the layout
        lay.addWidget(self.label)

    
    # the setText method
    def setText(self, text):
        # setting text to the label
        self.label.setText(text)




def main():
    app = QApplication(sys.argv)
    window = ChatGUI()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()