import random

def flip_coin() -> str:
    return "H" if random.random() < 0.5 else "T"

def flip_coins(n: int) -> list[str]:
    return [flip_coin() for x in range(n)]

def head_probability(n: int) -> float:
    return flip_coins(n).count("H") / n

print (head_probability(100000))