import random
import time
class char:
    def __init__(self, name, alive = True, maxtoxin = 25, toxin = 0):
        self.name = name
        self.maxtoxin = maxtoxin
        self.toxin = toxin
        self.alive = alive

    def die(self):
        print('you died')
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
        print(f'bot {self.name} died')
        self.alive = False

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
    beakers[random.randint(0,maxb-1)] = "Sarin"
    return(beakers)

def visual(maxb, danger):
    print('Scrambling!')
    time.sleep(2)
    display = beaker(maxb,danger)
    for i in range(25):
        random.shuffle(display)
        print(display)
        time.sleep(0.02)
    print(['?????','?????','?????','?????'])
def roundgo():
    b1 = bot(random.choice(["John", "Bart", "Ethan", "Ben"]))
    print(f"{ch.name} vs {b1.name}")
    b = beaker(startbeakers, danger)
    visual(4, 1)
    print('-------------------------------')
    print('Choose a beaker, 1-4.')
    chosen = int(input())
    b.pop(int(chosen)-1)
    print(f"{ch.name} drank beaker {chosen}")
    print(f'Bot {b1.name} is choosing...')
    time.sleep(1)
    bchosen = random.randint(0, startbeakers-2)
    b.pop(bchosen)
    print(f"{b1.name} drank beaker {bchosen}")
    time.sleep(1)
    print('DRINK!')
    time.sleep(0.3)
    if chosen == 'Sarin':
        print('You Died!')
        ch.die()
    elif bchosen == 'Sarin':
        print(f'{b1.name} Died!')
        b1 = bot(random.choice(["John", "Bart", "Ethan", "Ben"]))
        b1.die()
    return(b1.alive)



ch = char(input("name?"))


while ch.alive:
    round = 0
    startbeakers = 4
    danger = 1
    print(f'Welcome to round {round}!')
    roundgo()
    if roundgo():
        roundgo()
    round += 1
    startbeakers +=1
    danger +=1
    