"""vault_rooms.py - user-defined module: the four rooms (Version 2, recursion + ROOMS list)."""
import random

PENALTY = 10
CLUE_FILE = "clues.txt"
BUILT_IN_CLUES = ("key door key lamp door key", "red blue green red blue red yellow")
RIGHT_TRIPLES = ((3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29))
LETTERS = ("A", "B", "C")


def ask(player, checker, last=False):
    """True = solved, False = player quit. checker raises ValueError for invalid input."""
    while True:
        text = input(">> ").strip()
        if text.lower() == "quit":
            return False
        try:
            ok = checker(text)
        except ValueError:
            print(f"Invalid input. {PENALTY}-second penalty.")
            player.add_penalty(PENALTY)
            continue
        if ok:
            if not last:
                print("Door opened!")
            return True
        print(f"Wrong. {PENALTY}-second penalty.")
        player.add_penalty(PENALTY)


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def next_prime(n):
    n += 1
    while not is_prime(n):
        n += 1
    return n


def prime_door(player):
    start = random.randint(10, 90)
    target = next_prime(start)
    print(f"\nROOM 1: Enter the next prime number after {start}.")
    return ask(player, lambda t: int(t) == target)


def fib_term(first, second, position):
    """Recursive generalised Fibonacci term (position starts at 1)."""
    if position == 1:
        return first
    if position == 2:
        return second
    return fib_term(first, second, position - 1) + fib_term(first, second, position - 2)


def fibonacci_lock(player):
    first, second = random.randint(1, 9), random.randint(1, 9)
    shown = [fib_term(first, second, p) for p in range(1, 7)]
    target = fib_term(first, second, 7)
    print(f"\nROOM 2: {', '.join(map(str, shown))}, ?")
    return ask(player, lambda t: int(t) == target)


def is_right_angled(sides):
    a, b, c = sorted(sides)
    return a ** 2 + b ** 2 == c ** 2


def wrong_triangle(limit):
    while True:
        sides = tuple(sorted(random.randint(3, limit) for _ in range(3)))
        if sides[0] + sides[1] > sides[2] and not is_right_angled(sides):
            return sides


def triangle_gate(player):
    scale = random.randint(1, 3)                      # one multiplier for all three sides
    right = tuple(scale * s for s in random.choice(RIGHT_TRIPLES))
    options = [right]
    while len(options) < 3:
        candidate = wrong_triangle(max(right))
        if candidate not in options:
            options.append(candidate)
    random.shuffle(options)
    answer = LETTERS[options.index(right)]
    print("\nROOM 3: Which is a right-angled triangle?")
    print("   ".join(f"{LETTERS[i]}. {options[i]}" for i in range(3)))

    def checker(text):
        if text.upper() not in LETTERS:
            raise ValueError
        return text.upper() == answer

    return ask(player, checker)


def count_words(line):
    counts = {}
    for word in line.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def the_triple(line):
    winners = [w for w, n in count_words(line).items() if n == 3]
    return winners[0] if len(winners) == 1 else None


def load_clue_lines():
    try:
        with open(CLUE_FILE, encoding="utf-8") as handle:
            lines = [row.strip() for row in handle if row.strip()]
    except OSError:                                  # includes FileNotFoundError
        print(f"(No '{CLUE_FILE}' found - built-in clues will be used.)")
        lines = list(BUILT_IN_CLUES)
    usable = [row for row in lines if the_triple(row)]
    return usable or list(BUILT_IN_CLUES)


def secret_file(player):
    line = random.choice(load_clue_lines())
    target = the_triple(line)
    print(f"\nROOM 4: The file contains: {line}")
    print("Which word appears exactly three times?")

    def checker(text):
        if not text:
            raise ValueError
        return text.lower() == target

    return ask(player, checker, last=True)


ROOMS = [prime_door, fibonacci_lock, triangle_gate, secret_file]
