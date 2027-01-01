import socket

host = '127.0.0.1'
port = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as socky:
    socky.connect((host, port))
    print("connected to server")

    data = socky.recv(1024).decode('utf-8')
    print("Server: " + str(data))

    character = input("Romeo: Warrior\nWilthor: Mage\nLynx: Archer\n------\n:").strip().lower()
    socky.sendall(character.encode('utf-8'))

    while "wins" not in data: #i know this is wrong but idk how to frame the condition

        data = socky.recv(1024).decode('utf-8')
        print("Server: " + str(data))

        assault = input("enter attack type (basic, skill, ult): ") 

        socky.sendall(assault.encode('utf-8'))

        if "wins" in data:
            break

    data = socky.recv(1024).decode('utf-8')
    print("winner?: " + str(data))

        

    
    


