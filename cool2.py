import curses
import random
import time

COLORS = ["Red", "Yellow", "Green", "Blue"]
VALUES = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "Skip", "Rev", "+2"]

COLOR_PAIR_MAP = {
    "Red": 1,
    "Yellow": 2,
    "Green": 3,
    "Blue": 4,
    "Wild": 5,
    "Back": 6,
    "Selected": 7,
}

def build_deck():
    deck = []
    for color in COLORS:
        deck.append((color, "0"))
        for val in VALUES[1:]:
            deck.extend([(color, val), (color, val)])
    for _ in range(4):
        deck.append(("Wild", "Wild"))
        deck.append(("Wild", "+4"))
    random.shuffle(deck)
    return deck

def can_play(card, top_card, active_color):
    color, val = card
    _, top_val = top_card
    return color == "Wild" or color == active_color or val == top_val

def draw_cards(deck, discard, count):
    drawn = []
    for _ in range(count):
        if not deck:
            top = discard.pop()
            deck.extend(discard)
            discard.clear()
            discard.append(top)
            random.shuffle(deck)
        if deck:
            drawn.append(deck.pop())
    return drawn

def draw_ascii_card(win, y, x, card, selected=False, hidden=False):
    color, val = card
    pair_id = COLOR_PAIR_MAP["Back"] if hidden else COLOR_PAIR_MAP.get(color, 0)
    attr = curses.color_pair(pair_id) | (curses.A_BOLD if selected else 0)

    if hidden:
        lines = [
            "┌───────┐",
            "│░░░░░░░│",
            "│░ UNO ░│",
            "│░░░░░░░│",
            "└───────┘",
        ]
    else:
        top_lbl = val.ljust(5)
        bot_lbl = val.rjust(5)
        mid_lbl = color[:5].center(5)
        lines = [
            "┌───────┐",
            f"│ {top_lbl} │",
            f"│ {mid_lbl} │",
            f"│ {bot_lbl} │",
            "└───────┘",
        ]

    if selected:
        win.addstr(y - 1, x + 3, "▼", curses.color_pair(7) | curses.A_BOLD)

    for idx, line in enumerate(lines):
        try:
            win.addstr(y + idx, x, line, attr)
        except curses.error:
            pass

def choose_wild_color(stdscr, sh, sw):
    box_w, box_h = 36, 7
    by, bx = sh // 2 - box_h // 2, sw // 2 - box_w // 2
    win = curses.newwin(box_h, box_w, by, bx)
    win.box()
    win.addstr(1, 3, "Choose Wild Color:", curses.A_BOLD)
    win.addstr(3, 3, "[R]ed  [Y]ellow  [G]reen  [B]lue")
    win.refresh()

    c_map = {
        ord('r'): "Red", ord('R'): "Red",
        ord('y'): "Yellow", ord('Y'): "Yellow",
        ord('g'): "Green", ord('G'): "Green",
        ord('b'): "Blue", ord('B'): "Blue",
    }
    while True:
        ch = stdscr.getch()
        if ch in c_map:
            return c_map[ch]

def main(stdscr):
    curses.curs_set(0)
    curses.start_color()
    curses.use_default_colors()

    curses.init_pair(1, curses.COLOR_RED, -1)
    curses.init_pair(2, curses.COLOR_YELLOW, -1)
    curses.init_pair(3, curses.COLOR_GREEN, -1)
    curses.init_pair(4, curses.COLOR_CYAN, -1)
    curses.init_pair(5, curses.COLOR_MAGENTA, -1)
    curses.init_pair(6, curses.COLOR_WHITE, -1)
    curses.init_pair(7, curses.COLOR_WHITE, -1)

    deck = build_deck()
    player_hand = draw_cards(deck, [], 7)
    bot_hand = draw_cards(deck, [], 7)

    discard = [deck.pop()]
    while discard[-1][0] == "Wild":
        deck.insert(0, discard.pop())
        random.shuffle(deck)
        discard.append(deck.pop())

    active_color = discard[-1][0]
    turn = "player"
    selected_idx = 0
    status = "Your turn! Use Left/Right arrows & Enter to play, or 'P' to draw."

    while player_hand and bot_hand:
        sh, sw = stdscr.getmaxyx()
        if sh < 24 or sw < 65:
            stdscr.erase()
            stdscr.addstr(0, 0, "Terminal too small! Resize to at least 65x24.")
            stdscr.refresh()
            time.sleep(0.5)
            continue

        stdscr.erase()
        top_card = discard[-1]
        selected_idx = max(0, min(selected_idx, len(player_hand) - 1))

        # Header
        stdscr.addstr(0, 2, "=== TERMINAL ASCII UNO ===", curses.A_BOLD)
        stdscr.addstr(0, sw - 28, "[←/→] Select [Enter] Play [P] Draw")

        # Bot Hand (Top)
        stdscr.addstr(2, 2, f"BOT HAND ({len(bot_hand)} cards):")
        max_bot_show = min(len(bot_hand), (sw - 4) // 10)
        for i in range(max_bot_show):
            draw_ascii_card(stdscr, 3, 2 + i * 10, ("Back", ""), hidden=True)

        # Center Table: Draw Pile & Discard Pile
        center_x = sw // 2 - 12
        stdscr.addstr(9, center_x, f"DECK ({len(deck)})")
        draw_ascii_card(stdscr, 10, center_x, ("Back", ""), hidden=True)

        stdscr.addstr(9, center_x + 14, "DISCARD")
        draw_ascii_card(stdscr, 10, center_x + 14, top_card)

        color_attr = curses.color_pair(COLOR_PAIR_MAP[active_color]) | curses.A_BOLD
        stdscr.addstr(11, center_x + 25, "Active Color:")
        stdscr.addstr(12, center_x + 25, f"★ {active_color.upper()} ★", color_attr)

        # Status Bar
        stdscr.addstr(16, 2, f"> {status}", curses.A_BOLD)

        # Player Hand (Bottom)
        stdscr.addstr(18, 2, f"YOUR HAND ({len(player_hand)} cards):")
        cards_per_row = max(1, (sw - 4) // 10)
        start_idx = (selected_idx // cards_per_row) * cards_per_row
        visible_hand = player_hand[start_idx : start_idx + cards_per_row]

        for offset, card in enumerate(visible_hand):
            real_idx = start_idx + offset
            is_sel = (real_idx == selected_idx) and (turn == "player")
            y_pos = 19 if is_sel else 20
            draw_ascii_card(stdscr, y_pos, 2 + offset * 10, card, selected=is_sel)

        if len(player_hand) > cards_per_row:
            page = (selected_idx // cards_per_row) + 1
            total_pages = (len(player_hand) - 1) // cards_per_row + 1
            stdscr.addstr(18, 28, f"[Page {page}/{total_pages}]")

        stdscr.refresh()

        if turn == "player":
            key = stdscr.getch()
            if key in (ord('q'), ord('Q')):
                return
            elif key in (curses.KEY_LEFT, ord('a'), ord('A')):
                selected_idx = (selected_idx - 1) % len(player_hand)
            elif key in (curses.KEY_RIGHT, ord('d'), ord('D')):
                selected_idx = (selected_idx + 1) % len(player_hand)
            elif key in (ord('p'), ord('P')):
                drawn = draw_cards(deck, discard, 1)
                if drawn:
                    player_hand.extend(drawn)
                    status = f"You drew {drawn[0][0]} {drawn[0][1]}. Bot's turn."
                turn = "bot"
            elif key in (10, 13, curses.KEY_ENTER, ord(' ')):
                card = player_hand[selected_idx]
                if not can_play(card, top_card, active_color):
                    status = "Can't play that! Match color or value, or press 'P' to draw."
                    continue

                player_hand.pop(selected_idx)
                discard.append(card)
                color, val = card

                if color == "Wild":
                    active_color = choose_wild_color(stdscr, sh, sw)
                else:
                    active_color = color

                status = f"You played {color} {val}."
                if len(player_hand) == 1:
                    status += " UNO!"

                if val in ("Skip", "Rev"):
                    status += " Bot skipped! Your turn again."
                    turn = "player"
                elif val == "+2":
                    bot_hand.extend(draw_cards(deck, discard, 2))
                    status += " Bot draws 2 and loses turn!"
                    turn = "player"
                elif val == "+4":
                    bot_hand.extend(draw_cards(deck, discard, 4))
                    status += " Bot draws 4 and loses turn!"
                    turn = "player"
                else:
                    turn = "bot"

        else:
            time.sleep(1.0)
            playable = [c for c in bot_hand if can_play(c, top_card, active_color)]
            if playable:
                card = random.choice(playable)
                bot_hand.remove(card)
                discard.append(card)
                color, val = card

                if color == "Wild":
                    counts = {c: sum(1 for h in bot_hand if h[0] == c) for c in COLORS}
                    active_color = max(counts, key=counts.get)
                else:
                    active_color = color

                status = f"Bot played {color} {val}."
                if len(bot_hand) == 1:
                    status += " Bot yells UNO!"

                if val in ("Skip", "Rev"):
                    status += " Your turn is skipped!"
                    turn = "bot"
                elif val == "+2":
                    player_hand.extend(draw_cards(deck, discard, 2))
                    status += " You draw 2 and lose turn!"
                    turn = "bot"
                elif val == "+4":
                    player_hand.extend(draw_cards(deck, discard, 4))
                    status += " You draw 4 and lose turn!"
                    turn = "bot"
                else:
                    turn = "player"
            else:
                drawn = draw_cards(deck, discard, 1)
                if drawn:
                    bot_hand.extend(drawn)
                status = "Bot drew a card. Your turn!"
                turn = "player"

    # End Screen
    stdscr.erase()
    sh, sw = stdscr.getmaxyx()
    msg = "🎉 YOU WIN! YOU CLEARED ALL YOUR CARDS! 🎉" if not player_hand else "🤖 BOT WINS! BETTER LUCK NEXT TIME."
    stdscr.addstr(sh // 2 - 1, max(0, (sw - len(msg)) // 2), msg, curses.A_BOLD)
    sub = "Press 'R' to play again or 'Q' to quit."
    stdscr.addstr(sh // 2 + 1, max(0, (sw - len(sub)) // 2), sub)
    stdscr.refresh()

    while True:
        ch = stdscr.getch()
        if ch in (ord('r'), ord('R')):
            return main(stdscr)
        if ch in (ord('q'), ord('Q')):
            break

if __name__ == "__main__":
    curses.wrapper(main)
