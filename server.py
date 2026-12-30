import socket
host = '127.0.0.1'
port = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as socky:
    socky.bind((host, port))
    socky.listen(2)

    print("Waiting for player 1...")
    connection1 = socky.accept()
    print("player 1 connected")

    print("waiting for player 2...")
    connection2 = socky.accept()
    print("player 2 connected")

    print("both players connected")


    connection1.close()
    connection2.close()