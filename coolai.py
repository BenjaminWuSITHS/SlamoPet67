import random
import tkinter as tk
from tkinter import ttk
import pygame
from PIL import Image, ImageTk

pygame.mixer.init()


class char:

  def __init__(self, name, alive=True, maxtoxin=25, toxin=0):
    self.name = name
    self.maxtoxin = maxtoxin
    self.toxin = toxin
    self.alive = alive

  def die(self):
    self.alive = False

  def drink(self, poison):
    self.toxin += poison
    if self.toxin >= self.maxtoxin:
      self.die()


class bot:

  def __init__(self, name, alive=True, maxtoxin=25, toxin=0):
    self.name = name
    self.maxtoxin = maxtoxin
    self.toxin = toxin
    self.alive = alive

  def die(self):
    self.alive = False

  def regen(self):
    self.alive = True
    self.toxin = 0

  def drink(self, poison):
    self.toxin += poison
    if self.toxin >= self.maxtoxin:
      self.die()


class gui:

  def __init__(self, root):
    self.root = root
    self.root.title("Fun Roulette")
    self.root.geometry("1000x800")

    self.beaker_photos = []
    self.beaker_buttons = []

    # Game State Variables
    self.player = char("Player")
    self.bot = None
    self.room = 1
    self.round_num = 1
    self.danger = 1
    self.startbeakers = 4
    self.beakers_list = []
    self.can_click = False

    self.setui()

  def setui(self):
    self.main_frame = ttk.Frame(self.root)
    self.main_frame.pack(pady=10)

    # Top status / instructions
    self.status_label = ttk.Label(
        self.main_frame, text="Enter your name to begin:", font=("Arial", 16)
    )
    self.status_label.pack(pady=5)

    # Name entry for the player
    self.name_entry = ttk.Entry(self.main_frame, font=("Arial", 14))
    self.name_entry.insert(0, "Player 1")
    self.name_entry.pack(pady=5)

    # Main Image (Scientist / Explosion)
    self.img_label = ttk.Label(self.main_frame)
    self.img_label.pack(pady=5)

    # BOT NAME LABEL (Positioned right below the scientist image)
    self.bot_name_label = ttk.Label(
        self.main_frame, text="", font=("Arial", 18, "bold"), foreground="red"
    )
    self.bot_name_label.pack(pady=5)

    # Start / Next Button
    self.startb = ttk.Button(
        self.main_frame, text="Start Game", command=self.start_game
    )
    self.startb.pack(pady=10)

    # Beakers Container
    self.beakers_frame = ttk.Frame(self.root)
    self.beakers_frame.pack(pady=20)

  def show_scientist_image(self):
    try:
      img = Image.open("scientist.jpg")
      img = img.resize((400, 400), Image.Resampling.LANCZOS)
      self.photo = ImageTk.PhotoImage(img)
      self.img_label.config(image=self.photo, text="")
    except FileNotFoundError:
      self.img_label.config(
          image="", text="[scientist.jpg not found]", font=("Arial", 14)
      )

  def trigger_big_explosion(self):
    # Hide beakers and bot name for dramatic effect
    self.beakers_frame.pack_forget()
    self.bot_name_label.pack_forget()

    # Load and display a BIG explosion image
    try:
      exp_img = Image.open("explosion.jpg")
      exp_img = exp_img.resize((750, 500), Image.Resampling.LANCZOS)
      self.explosion_photo = ImageTk.PhotoImage(exp_img)
      self.img_label.config(image=self.explosion_photo, text="")
    except FileNotFoundError:
      self.img_label.config(
          image="",
          text="💥 KABOOM! 💥\n[explosion.jpg not found]",
          font=("Arial", 36, "bold"),
          foreground="red",
      )

    # Flash red background and shake window
    self.explosion_effect(0)

  def explosion_effect(self, step):
    if step < 8:
      bg_color = "#ff2a2a" if step % 2 == 0 else "#1a0000"
      self.root.configure(bg=bg_color)
      offset_x = random.randint(-15, 15)
      offset_y = random.randint(-15, 15)
      self.main_frame.pack_configure(
          padx=max(0, 20 + offset_x), pady=max(0, 10 + offset_y)
      )
      self.root.after(60, lambda: self.explosion_effect(step + 1))
    else:
      self.root.configure(bg="SystemButtonFace")
      self.main_frame.pack_configure(padx=0, pady=10)
      self.startb.config(text="Play Again", command=self.restart_game)
      self.startb.pack(pady=10)

  def start_game(self):
    entered_name = self.name_entry.get().strip()
    if entered_name:
      self.player.name = entered_name

    # Hide name entry and start button
    self.name_entry.pack_forget()
    self.startb.pack_forget()

    self.show_scientist_image()
    self.room = 1
    self.setup_new_room()

  def setup_new_room(self):
    # Spawn a new bot and reset room counters
    self.bot = bot(random.choice(["John", "Bart", "Ethan", "Ben"]))
    self.bot.regen()
    self.round_num = 1
    self.danger = 1
    self.startbeakers = 4

    # Make sure bot label and beakers frame are visible
    self.bot_name_label.pack(pady=5)
    self.beakers_frame.pack(pady=20)

    # Update Bot Name below scientist
    self.bot_name_label.config(text=f"VS BOT: {self.bot.name}")
    self.start_round()

  def generate_beakers(self, maxb, danger):
    beakers = ["Water"] * maxb
    indices = random.sample(range(maxb), danger)
    for idx in indices:
      beakers[idx] = "Sarin"
    return beakers

  def start_round(self):
    self.can_click = False
    self.beakers_list = self.generate_beakers(self.startbeakers, self.danger)
    self.update_beakers_ui(self.startbeakers)

    self.status_label.config(
        text=(
            f"Room {self.room} | Round {self.round_num} ({self.danger} Sarin,"
            f" {self.startbeakers - self.danger} Water)\nScrambling beakers..."
        )
    )
    self.scramble_animation(0)

  def scramble_animation(self, step):
    if step < 15:
      temp_display = list(self.beakers_list)
      random.shuffle(temp_display)
      for i, btn in enumerate(self.beaker_buttons):
        btn.config(text=temp_display[i], compound="top")
      self.root.after(60, lambda: self.scramble_animation(step + 1))
    else:
      for i, btn in enumerate(self.beaker_buttons):
        btn.config(text=f"Beaker #{i+1}", compound="top")
      self.status_label.config(
          text=(
              f"Room {self.room} | Round {self.round_num}\n{self.player.name},"
              " click a beaker to drink!"
          )
      )
      self.can_click = True

  def update_beakers_ui(self, count):
    for widget in self.beakers_frame.winfo_children():
      widget.destroy()
    self.beaker_photos.clear()
    self.beaker_buttons.clear()

    try:
      raw_beaker = Image.open("beaker.jpg")
      raw_beaker = raw_beaker.resize((80, 80), Image.Resampling.LANCZOS)
    except FileNotFoundError:
      raw_beaker = None

    for i in range(count):
      if raw_beaker:
        photo = ImageTk.PhotoImage(raw_beaker)
        self.beaker_photos.append(photo)
        btn = ttk.Button(
            self.beakers_frame,
            text=f"Beaker #{i+1}",
            image=photo,
            compound="top",
            command=lambda idx=i: self.on_beaker_click(idx),
        )
      else:
        btn = ttk.Button(
            self.beakers_frame,
            text=f"Beaker #{i+1}",
            command=lambda idx=i: self.on_beaker_click(idx),
        )
      btn.pack(side="left", padx=8)
      self.beaker_buttons.append(btn)

  def on_beaker_click(self, chosen):
    if not self.can_click:
      return
    self.can_click = False

    self.beaker_buttons[chosen].config(state="disabled")
    self.status_label.config(
        text=(
            f"{self.player.name} chose Beaker #{chosen + 1}.\nBot"
            f" {self.bot.name} is choosing..."
        )
    )

    self.root.after(1000, lambda: self.bot_turn(chosen))

  def bot_turn(self, player_chosen):
    available = [i for i in range(self.startbeakers) if i != player_chosen]
    bot_chosen = random.choice(available)

    self.beaker_buttons[bot_chosen].config(state="disabled")
    self.status_label.config(
        text=(
            f"{self.player.name} chose #{player_chosen + 1} | {self.bot.name}"
            f" chose #{bot_chosen + 1}\nDRINKING..."
        )
    )

    self.root.after(1000, lambda: self.resolve_round(player_chosen, bot_chosen))

  def resolve_round(self, player_chosen, bot_chosen):
    player_liquid = self.beakers_list[player_chosen]
    bot_liquid = self.beakers_list[bot_chosen]

    self.beaker_buttons[player_chosen].config(text=f"You:\n{player_liquid}")
    self.beaker_buttons[bot_chosen].config(
        text=f"{self.bot.name}:\n{bot_liquid}"
    )

    if player_liquid == "Sarin":
      self.player.drink(25)
    if bot_liquid == "Sarin":
      self.bot.drink(25)

    # Check win/loss conditions
    if not self.player.alive:
      self.status_label.config(
          text=f"YOU DRANK SARIN AND DIED!\nGame Over in Room {self.room}."
      )
      self.trigger_big_explosion()
    elif not self.bot.alive:
      self.status_label.config(
          text=(
              f"{self.bot.name} DRANK SARIN AND DIED!\nAdvancing to Room"
              f" {self.room + 1}..."
          )
      )
      self.room += 1
      self.root.after(2500, self.setup_new_room)
    else:
      self.status_label.config(
          text="Both drank Water! No one died. Preparing next round..."
      )
      self.round_num += 1
      self.danger += 1
      self.startbeakers += 1
      self.root.after(2000, self.start_round)

  def restart_game(self):
    self.player = char(self.player.name)
    self.startb.pack_forget()
    self.show_scientist_image()
    self.room = 1
    self.setup_new_room()


if __name__ == "__main__":
  root = tk.Tk()
  app = gui(root)
  root.mainloop()
