import socket

host = '127.0.0.1'
port = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STRING) as socky:
    socky.connect((host, port))
    print("connected to server")
    