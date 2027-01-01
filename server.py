import socket
from combat import Fighter
from combat import Match

host = '127.0.0.1'
port = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as socky:
    socky.bind((host, port))
    socky.listen(2)

    print("Waiting for player 1...")
    connection1, address1 = socky.accept()
    print("player 1 connected")

    print("waiting for player 2...")
    connection2, address2 = socky.accept()
    print("player 2 connected")

    print("both players connected")

    def messageBoth(message):
        connection1.sendall(message.encode('utf-8'))
        connection2.sendall(message.encode('utf-8'))

    messageBoth("match will start soon. Select a player. (Name)")

    char1 = connection1.recv(1024).decode('utf-8')
    char2 = connection2.recv(1024).decode('utf-8')

    #create actual combatants
    combatant1 = Fighter("romeo", 100000, 100, True, 0, 6, "warrior")
    combatant2 = Fighter("wilthor", 75000, 125, True, 0, 9, "mage")
    combatant3 = Fighter("lynks", 50000, 150, True, 0, 6, "archer")

    fighterlist = [combatant1, combatant2, combatant3]

    #more combatants?

    final1 = None
    final2 = None
    round = 0

    for fighter in fighterlist:
        if(char1 == fighter.getName()):
            final1 = fighter
        if(char2 == fighter.getName()):
            final2 = fighter

    war = Match(final1, final2)

    def router(attack, player):
        if(attack == "basic"):
            return player.basicAtk()
        elif(attack == "skill"):
            return player.resoSkill()
        elif(attack == "ult"):
            return player.ultimate()
        else:
            print("not a valid command. try again")
            return "string"
        
    while(final1.health > 0 and final2.health > 0):
        messageBoth("----------player 1's turn---------")
        mess = "round "+ round + ":"
        messageBoth(mess)
        messageBoth("player 1 energy: ", final1.energy, "player 1 health: ", final1.health)
        messageBoth("-------------------")

        assault = connection1.recv(1024).decode('utf-8')
        
        assault = router(assault, final1)
        while(isinstance(assault, str)):
            assault = connection1.recv(1024).decode('utf-8')
            assault = router(assault, final1)

        
        if(final2.health - assault > 0):
            final2.health = final2.health - assault 
        else:
            final2.health = 0
            final2.alive = False 
            break
        messageBoth("------------player 2's turn------------")
        messageBoth("player 2 energy: ", final2.energy, "player 2 health: ", final2.health) 

        assault2 = connection2.recv(1024).decode('utf-8')
        assault2 = router(assault2, final2)
        while(isinstance(assault2, str)):
            assault2 = connection2.recv(1024).decode('utf-8')
            assault2 = router(assault2, final2)

        if(final1.health - assault2 > 0): 
            final1.health = final1.health - assault2
        else:
            final1.health = 0
            final1.alive = False
            
        round = round + 1
    if(final1.health != 0):
        print("player 1 wins!")
    else:
        print("player 2 wins!")











