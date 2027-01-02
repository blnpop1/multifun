import socket
import copy
import random
from combat import Fighter
from combat import Match
#ip for local testing 
host = '127.0.0.1'
port = 65432
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as socky:
    socky.bind((host, port))
    socky.listen(2)

    print("Waiting for player 1...")
    connection1, address1 = socky.accept()
    print("player 1 connected")

    bot = connection1.recv(1024).decode('utf-8').strip().lower()
    if(bot == "n"):
        print("waiting for player 2...")
        connection2, address2 = socky.accept()
        print("player 2 connected")
        print("both players connected")

    def messageBoth(message):
        connection1.sendall(message.encode('utf-8'))
        if(bot == "n"):
            connection2.sendall(message.encode('utf-8'))

    

    messageBoth("match will start soon. Select a player. (Name)\n")

    char1 = connection1.recv(1024).decode('utf-8').strip().lower()
    char2 = None
    if(bot == "n"):
        char2 = connection2.recv(1024).decode('utf-8').strip().lower()
    else:
        char2 = "romeo"

    #create actual combatants
    combatant1 = Fighter("romeo", 100000, 100, True, 0, 6, "warrior")
    combatant2 = Fighter("wilthor", 75000, 125, True, 0, 9, "mage")
    combatant3 = Fighter("lynks", 50000, 150, True, 0, 6, "archer")

    fighterlist = [combatant1, combatant2, combatant3]
    dubLst = copy.deepcopy(fighterlist)

    #more combatants?


    #declare 2 player combatants

    final1 = None
    final2 = None
    round = 0

    for i in range(0, len(fighterlist)):
        if(char1 == fighterlist[i].getName()):
            final1 = fighterlist[i]
        if(char2 == fighterlist[i].getName()):
            final2 = dubLst[i]

    war = Match(final1, final2)

    def router(attack, player):
        if(attack == "basic"):
            return player.basicAtk()
        elif(attack == "skill"):
            return player.resoSkill()
        elif(attack == "ult"):
            return player.ultimate() 
        else:
            return "string"
        
    while(final1.health > 0 and final2.health > 0):
        messageBoth("----------player 1's turn---------\n")
        mess = "round " + str(round) + ":\n"
        messageBoth(mess)
        messageBoth("player 1 energy: " + str(final1.energy) + " player 1 health: " + str(final1.health) + "\n")
        messageBoth("-------------------\n")
        connection1.sendall("Your turn:\n".encode('utf-8'))

        assault = connection1.recv(1024).decode('utf-8').strip().lower()
        
        assault = router(assault, final1)
        while(isinstance(assault, str)):
            connection1.sendall("invalid command/insufficient energy. try again.\n".encode('utf-8'))
            connection1.sendall("Your turn:\n".encode('utf-8'))
            assault = connection1.recv(1024).decode('utf-8') .strip().lower()
            assault = router(assault, final1)

        
        if(final2.health - assault > 0):
            final2.health = final2.health - assault 
        else:
            final2.health = 0
            final2.alive = False 
            break
        messageBoth("------------player 2's turn------------\n")
        messageBoth("player 2 energy: " + str(final2.energy) + " player 2 health: " + str(final2.health) + "\n") 
        messageBoth("--------------\n")
        if(bot == "n"):
            connection2.sendall("Your turn:\n".encode('utf-8'))
        if bot == "n":
            assault2 = connection2.recv(1024).decode('utf-8').strip().lower()
        else: 
            if(final2.energy == final2.cap):
                assault2 = "ult"
            elif(final2.energy > 0):
                num = random.randint(1, 3)
                if(num == 2):
                    assault2 = "skill"
                else:
                    assault2 = "basic"
            else:
                assault2 = "basic"

        assault2 = router(assault2, final2)
        if(bot == "n"):
            while(isinstance(assault2, str)):
                connection2.sendall("invalid command. try again.\n".encode('utf-8'))
                connection2.sendall("Your turn:\n".encode('utf-8'))
                assault2 = connection2.recv(1024).decode('utf-8').strip().lower()
                assault2 = router(assault2, final2)

        if(final1.health - assault2 > 0): 
            final1.health = final1.health - assault2
        else:
            final1.health = 0
            final1.alive = False
            
        round = round + 1
    if(final1.health != 0):
        messageBoth("player 1 wins!\n") 
    else:
        messageBoth("player 2 wins!\n")











