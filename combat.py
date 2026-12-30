#100 is average stats
#warrior, mage, archer
#make it a text based gamey then link it up to gui
import time
#use time as flow tester
class fighter:

    def __init__(self, name, health, attack, alive, energy, cap, classs):
        self.name = name
        self.health = health
        self.attack = attack
        self.alive = alive
        self.energy = energy
        self.cap = cap
        self.classs = classs

    def basicAtk(self):
        def energyChanger(amt):
            if(self.energy + amt > self.cap):
                self.energy = self.cap
                print("energy maximized!")
            else:
                self.energy = self.energy + amt

        if(self.alive):
            if(self.classs == "warrior"):
                energyChanger(2)
                return self.attack * 14
            elif(self.classs == "mage"):
                energyChanger(3)
                return self.attack * 8
            else:
               energyChanger(2)
               return self.attack * 11

        else:
            return "string"

    def resoSkill(self):
        clamp = False
        def energyChanger():
            nonlocal clamp
            if(self.energy - 1 < 0):
                print("energy insufficient!")
                self.energy = 0
                clamp = True
            else:
                self.energy = self.energy - 1
                clamp = False

        if(self.alive):
            if(self.classs == "warrior"):
                energyChanger()
                if(not clamp):
                    return self.attack * 23
                return "string"
            elif(self.classs == "mage"):
                energyChanger()
                if(not clamp):
                    return self.attack * 38
                return "string"
            else:
                energyChanger()
                if(not clamp):
                    return self.attack * 27
                return "string"
            
    def ultimate(self):
        if(self.alive and self.cap == self.energy):
            self.energy = 0
            if(self.classs == "warrior"):
                return self.attack * 200
            if(self.classs == "mage"):
                return (self.health / 2) + (self.attack * self.cap)
            if(self.classs == "archer"):
                return (self.attack * 200)
        else:
            print("energy insufficient")
            return "string"
                
class Match: 
    def __init__(self, player1, player2):
        self.player1 = player1
        self.player2 = player2
        self.round = 0

    def battle(self):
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
        while(self.player1.health > 0 and self.player2.health > 0):

            print("round", self.round, ":")
            print("player 1 energy: ", self.player1.energy, "health: ", self.player1.health)

            assault = input("enter attack type (basic, skill, ult): ")
            assault = router(assault, self.player1)
            while(isinstance(assault, str)):
                assault = input("enter attack type (basic, skill, ult): ")
                assault = router(assault, self.player1)
            
            if(self.player2.health - assault > 0):
                self.player2.health = self.player2.health - assault 
            else:
                self.player2.health = 0
                self.player2.alive = False
                break
    
            print("player 2 energy: ", self.player2.energy, "health: ", self.player2.health) 

            assault2 = input("enter attack type (basic, skill, ult): ")
            assault2 = router(assault2, self.player2)
            while(isinstance(assault2, str)):
                assault2 = input("enter attack type (basic, skill, ult): ")
                assault2 = router(assault2, self.player2)
            if(self.player1.health - assault2 > 0):
                self.player1.health = self.player1.health - assault2
            else:
                self.player1.health = 0
                self.player1.alive = False
                
            self.round = self.round + 1
        if(self.player1.health != 0):
            print("player 1 wins!")
        else:
            print("player 2 wins!")
        


combatant1 = fighter("romeo", 100000, 100, True, 0, 6, "warrior")
combatant2 = fighter("wilthor", 75000, 125, True, 0, 9, "mage")
combatant3 = fighter("lynks", 50000, 150, True, 0, 6, "archer")

#perhaps add more combatants to choose?
#print statements pending

war1 = Match(combatant1, combatant2)
war1.battle()





