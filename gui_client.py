import tkinter as tk
from tkinter.scrolledtext import ScrolledText
import threading
import socket

import queue

host = '127.0.0.1'
port = 65432 

#logic still messy handle this later
Qobj = queue.Queue()

socky = socket.socket(socket.AF_INET, socket.SOCK_STREAM)



data = None
with socky:
    socky.connect(host, port)
    stop = threading.Event()
    def collector():
        while not stop.is_set():
            data = socky.recv(1024).decode('utf-8')

    sider = threading.Thread(target=collector, args=(socky,), daemon=True)
    sider.start()

    pass #if all the socket stuff is being handled in client and server, why bother here?
    #have not closed socket


root = tk.Tk()
root.title("Turn Game")
root.geometry("700x400")


message = "starting"
round = 0

def updateText(type):
    if(type == 1):
        label1.config(text="casted basic attack")
    elif(type == 2):
        label1.config(text="casted Skill")
    elif(type == 3):
        label1.config(text = "casted Ultimate")

def setButtons(boo, btn):
    def modify():
        if(btn == button1):
            boo1 = not boo1
        elif(btn == button2):
            boo2 = not boo2
        elif(btn == button3):
            boo3 = not boo3

    if(not boo):
        btn.config(state=tk.DISABLED)
        modify()
    else:
        btn.config(state=tk.NORMAL)
        modify()

label1 = tk.Label(root, text=message, font = ("Arial", 14))
label1.pack(pady=10)

boo1 = True
button1 = tk.Button(root, text="Basic Attack", font = ("Arial", 14), command = lambda: [updateText(1), setButtons(boo1, button1)])
button1.pack(pady = 10)

boo2 = True
button2 = tk.Button(root, text="Skill", font = ("Arial", 14), command = lambda: [updateText(2), setButtons(boo2, button2)])
button2.pack(pady = 10)

boo3 = True
button3 = tk.Button(root, text = "Ultimate", font = ("Arial", 14), command = lambda: [updateText(3), setButtons(boo3, button3)])
button3.pack(pady=10)

line = None

def log_line():
    lines = data.split("\n")
    for i in range(0, len(data)):
        line = lines[i]
        full_text.insert(tk.END, line)

#thread stop
stop.set()
sider.join()
#might not go here but wtv

full_text = ScrolledText(root, width=10, height = 50, wrap=tk.WORD, font= ("Arial", 14), command = lambda: log_line())
full_text.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)


    




root.mainloop() 