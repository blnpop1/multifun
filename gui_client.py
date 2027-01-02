import tkinter as tk

root = tk.Tk()
root.title("Turn Game")
root.geometry("700x400")

message = ""
message2 = ""
round = 0

def updateText():
    label1.config(text="casted basic attack")

label1 = tk.Label(root, text=message, font = ("Arial", 14))
label1.pack(pady=50)

label2 = tk.Label(root, text=message2, font = ("Arial", 14))
label2.pack(pady=50)

label3 = tk.Label(root, text = str(round), font = ("Arial", 14))
label3.pack(pady=50)

label4 = tk.Label(root, text = message, font = ("Arial", 14))
label4.pack(pady = 50)

button1 = tk.Button(root, text="Basic Attack", font = ("Arial", 14), command = updateText)
button1.pack(pady = 50)

button2 = tk.Button(root, text="Skill", font = ("Arial", 14))
button2.pack(pady =50)

button3 = tk.Button(root, text = "Ultimate", font = ("Arial", 14))
button3.pack(pady=50)



root.mainloop() 