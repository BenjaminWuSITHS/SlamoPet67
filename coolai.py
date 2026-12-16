import random
import time

class Char:
    def __init__(self, name, alive=True, maxtoxin=25, toxin=0):
        self.name = name
        self.maxtoxin = maxtoxin
        self.toxin = toxin
        self.alive = alive

    def die(self):
        print(f"{self.name} died!")
        self.alive = False

    def drink(self, poison):
        self.toxin += poison

        if poison > 0:
            print(f"{self.name} drank SARIN!")
        else:
            print(f"{self.name} drank water.")

        if self.toxin >= self.maxtoxin:
            self.die()


class Bot(Char):
    pass


def create_beakers(amount):
    beakers = ["Water"] * amount
    beakers[random.randint(0, amount - 1)] = "Sarin"
    return beakers


def scramble_animation(amount):
    print("\nScrambling beakers...")
    display = create_beakers(amount)

    for _ in range(25):
        random.shuffle(display)
        print(display)
        time.sleep(0.05)

    print("Done!\n")


player = Char(input("Enter your name: "))
bot = Bot(random.choice(["John", "Bart", "Ethan", "Ben"]))

print(f"\nYou are playing against {bot.name}.")

beakers = create_beakers(4)

scramble_animation(4)

turn = 1

while player.alive and bot.alive:

    print(f"\n--- Round {turn} ---")

    print("Beakers remaining:", len(beakers))

    choice = int(input(f"Pick a beaker (1-{len(beakers)}): ")) - 1

    liquid = beakers.pop(choice)

    if liquid == "Sarin":
        player.drink(25)
    else:
        player.drink(0)

    if not player.alive:
        break

    time.sleep(1)

    if beakers:
        bot_choice = random.randint(0, len(beakers) - 1)

        print(f"\n{bot.name} picks a beaker...")
        time.sleep(1)

        liquid = beakers.pop(bot_choice)

        if liquid == "Sarin":
            bot.drink(25)
        else:
            bot.drink(0)

    if not bot.alive:
        break

    if len(beakers) == 0:
        print("\nNew round begins!")
        beakers = create_beakers(4)
        scramble_animation(4)

    turn += 1


print("\nGAME OVER")

if player.alive:
    print("YOU WIN!")
else:
    print(f"{bot.name} wins!")