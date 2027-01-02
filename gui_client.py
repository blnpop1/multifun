import tkinter as tk
from tkinter.scrolledtext import ScrolledText
import threading
import socket
import random
import queue

host = '127.0.0.1'
port = 65432 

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

label1 = tk.Label(root, text=message, font = ("Arial", 14))
label1.pack(pady=10)

button1 = tk.Button(root, text="Basic Attack", font = ("Arial", 14), command = lambda: updateText(1))
button1.pack(pady = 10)

button2 = tk.Button(root, text="Skill", font = ("Arial", 14), command = lambda: updateText(2))
button2.pack(pady =10)

button3 = tk.Button(root, text = "Ultimate", font = ("Arial", 14), command = lambda: updateText(3))
button3.pack(pady=10)

full_text = ScrolledText(root, width=10, height = 50, wrap=tk.WORD, font= ("Arial", 14))
full_text.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
full_text.insert() #add stuff from server/client here




root.mainloop() 