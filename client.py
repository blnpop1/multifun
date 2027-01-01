import socket

host = '127.0.0.1'
port = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as socky:
    socky.connect((host, port))
    print("connected to server")

    data = socky.recv(1024).decode('utf-8')
    print("Server: " + str(data)) 

    character = input("Romeo: Warrior\nWilthor: Mage\nLynks: Archer\n------\n:").strip().lower()
    
    while character != "romeo" and character != "wilthor" and character != "lynks":
        character = input("Romeo: Warrior\nWilthor: Mage\nLynks: Archer\n------\n:").strip().lower()

    socky.sendall(character.encode('utf-8'))

    while "wins" not in data: 

        data = socky.recv(1024).decode('utf-8')
        print("Server: " + str(data))

        if("Your turn:" in data):
            assault = input("enter attack type (basic, skill, ult): ").strip().lower()
            socky.sendall(assault.encode('utf-8'))

        #loose break propmt, will fail if 'wins is anywhere else in the code'
        if "wins" in data: 
            break

        

    
    


