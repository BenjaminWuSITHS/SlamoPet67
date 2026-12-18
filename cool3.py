import random
import time
import pygame
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import ttk
pygame.mixer.init()
class gui:
    def __init__(self, root):
        self.root = root
        self.root.title("fun roulette")
        self.root.geometry("2000x700")

        self.setui()
        self.beaker_photos = []

    def setui(self):
        frame = ttk.Frame(self.root)
        frame.pack()
        self.title = ttk.Label(frame, text="")
        self.title.pack()
        self.img = ttk.Label(frame)
        self.img.pack()
        self.startb = ttk.Button(frame, text="start", command=self.start)
        self.startb.pack()
        self.beakers = ttk.Frame(self.root)
        self.beakers.pack()
                

    def start(self):
        self.startb.pack_forget()
        img = Image.open(f"scientist.jpg")
        img = img.resize((500, 500), Image.Resampling.LANCZOS)
        self.photo = ImageTk.PhotoImage(img)
        self.img.config(image=self.photo)
        beaker_count = 4 
        self.update_beakers(beaker_count)

    def update_beakers(self, count):
        for widget in self.beakers.winfo_children():
            widget.destroy()
        self.beaker_photos.clear()

        raw_beaker = Image.open("beaker.jpg")
        raw_beaker = raw_beaker.resize((80, 80), Image.Resampling.LANCZOS)

        for i in range(count):
            photo = ImageTk.PhotoImage(raw_beaker)
            self.beaker_photos.append(photo)
            
            btn = ttk.Button(
                self.beakers, 
                image=photo, 
                command=lambda idx=i: self.on_beaker_click(idx)
            )
            btn.pack(side="left", padx=5)

    def on_beaker_click(self, beaker_index):
        print(f"Clicked beaker #{beaker_index + 1}")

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
root = tk.Tk()
app = gui(root)
root.mainloop()

ch = char(input("name?"))


while ch.alive:
    room = 1
    print(f'Welcome to Room {room}!')
    newround()
    room += 1

    