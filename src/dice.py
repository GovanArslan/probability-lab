import random

def roll_die() -> int:
    return random.randint(1, 6)

def roll_dice(n: int) -> list[int]:
    return [roll_die() for x in range(n)]

def average_roll(n: int) -> float:
    totaal = roll_dice(n)
    return sum(totaal) / len(totaal)