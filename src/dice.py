import random

def roll_die() -> int:
    return random.randint(1, 6)

def roll_dice(n: int) -> list[int]:
    beurten = []
    for i in range(n):
        beurten.append(roll_die())
    return beurten

def average_roll(n: int) -> float:
    totaal = roll_dice(n)
    return sum(totaal) / len(totaal)


print(average_roll(10))
print(average_roll(100))
print(average_roll(1000))
print(average_roll(100000))