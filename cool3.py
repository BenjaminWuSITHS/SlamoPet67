import random
import time
class char:
    def __init__(self, name, alive = True, maxtoxin = 25, toxin = 0):
        self.name = name
        self.maxtoxin = maxtoxin
        self.toxin = toxin
        self.alive = alive

    def die(self):
        self.alive = False

    def drink(self, poison):
        self.toxin += poison
        if self.maxtoxin == self.toxin:
            self.die()

class bot:
    def __init__(self, name, alive = True, maxtoxin = 25, toxin = 0):
        self.name = name
        self.maxtoxin = maxtoxin
        self.toxin = toxin
        self.alive = alive

    def die(self):
        self.alive = False

    def regen(self):
        self.alive = True

    def drink(self, poison):
        self.toxin += poison
        if self.maxtoxin == self.toxin:
            self.die()


liquids = [
{
    'name': 'Water',
    'formula': 'H2O',
    'toxic': 0,
},
{
    'name': 'Sarin',
    'formula': 'C4H10FO2P',
    'toxic': 25,
},
]


def beaker(maxb, danger):
    beakers = ['Water']*maxb
    sarinnum=0
    while sarinnum != danger:
        sarinnum=0
        beakers[random.randint(0,maxb-1)] = "Sarin"
        for i in beakers:
            if i == "Sarin":
                sarinnum+=1
    return(beakers)

def visual(maxb, danger):
    print('Scrambling!')
    time.sleep(2)
    display = beaker(maxb,danger)
    for i in range(25):
        random.shuffle(display)
        print(display)
        time.sleep(0.02)
    print(['?????']*maxb)

def newround():
    b1 = bot(random.choice(["John", "Bart", "Ethan", "Ben"]))
    b1.regen()
    round=1
    danger=1
    startbeakers = 4
    while b1.alive and ch.alive:
        print(f"{ch.name} vs {b1.name}, round {round}")
        b = beaker(startbeakers, danger)
        visual(startbeakers, danger)
        print('-------------------------------')
        print(f'Choose a beaker, 1-{startbeakers}.')
        chosen = int(input())-1
        print(f"{ch.name} chooses beaker {chosen+1}")
        print(f'Bot {b1.name} is choosing...')
        time.sleep(1)
        bchosen=chosen
        while bchosen == chosen:
            bchosen = random.randint(0, startbeakers-1)
        if b[chosen] == 'Sarin':
            youwilldie = True
            botwilldie = False
        elif b[bchosen] == 'Sarin':
            botwilldie = True
            youwilldie = False
        else:
            botwilldie = False
            youwilldie = False
        b.pop(bchosen)
        b.pop(int(chosen))
        print(f"{b1.name} chooses beaker {bchosen+1}")
        time.sleep(1)
        print('DRINK!')
        time.sleep(0.3)
        if youwilldie == True:
            print('You Died!')
            ch.die()
        elif botwilldie == True:
            print(f'{b1.name} Died!')
            b1.die()
        else:
            print('Noone died, keep going!')
            round+=1
            danger+=1
            startbeakers +=1


ch = char(input("name?"))


while ch.alive:
    room = 1
    print(f'Welcome to Room {room}!')
    newround()
    room += 1

    