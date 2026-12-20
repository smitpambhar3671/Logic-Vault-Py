"""LogicVault - Version 2: Player class, timer and menu. Rooms and leaderboard are separate modules."""
import time

import leaderboard
import vault_rooms


class Player:
    """Holds the name, the penalty seconds and the final escape time."""

    def __init__(self, name):
        self.name = name
        self.penalties = 0
        self.time_taken = 0
        self.escape_time = 0
        self._started = None

    def start_timer(self):
        self._started = time.time()

    def add_penalty(self, seconds):
        self.penalties += seconds

    def stop_timer(self):
        self.time_taken = round(time.time() - self._started)
        self.escape_time = self.time_taken + self.penalties


def get_name():
    name = ""
    while not name:
        name = input("Enter your name: ").strip()
        if name.lower() == "quit":
            return None
        if not name:
            print("Please type a name.")
    return name


def play():
    name = get_name()
    if name is None:
        print("Game cancelled. No score saved.")
        return
    player = Player(name)
    print(f"Good luck, {name}! Type 'quit' to give up (no score is saved).")
    player.start_timer()
    for room in vault_rooms.ROOMS:
        if not room(player):
            print("You quit the game. No score saved.")
            return
    player.stop_timer()
    print("You escaped!")
    print(f"Time: {player.time_taken} s Penalty: {player.penalties} s Escape time: {player.escape_time} s")
    leaderboard.add(player.name, player.escape_time)


def show_board():
    entries = leaderboard.top(5)
    print("\n===== LEADERBOARD (Top 5) =====")
    if not entries:
        print("No scores yet. Be the first to escape!")
        return
    print(f"{'#':<4}{'Name':<14}{'Escape time':<13}Date")
    for position, e in enumerate(entries, 1):
        print(f"{position:<4}{e['name']:<14}{str(e['escape_time']) + ' s':<13}{e['date']}")


def main():
    running = True
    while running:
        print("\n===== LOGICVAULT =====")
        print("1. Start game")
        print("2. View leaderboard")
        print("3. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            play()
        elif choice == "2":
            show_board()
        elif choice == "3":
            print("Goodbye!")
            running = False
        else:
            print("Please enter 1, 2 or 3.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGame closed.")
