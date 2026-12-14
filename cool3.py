import random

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
names = ['john', 'bart', 'ethan','ben']
ch = char(input("name?"))
b1 = bot(f"bot {names[random.randint(0,3)]}")

def beaker(maxb, danger):
    beakers = ['Water']*maxb
    beakers[random.randint(0,maxb)] = "Sarin"
    print(beakers)


beaker(4, 1)
