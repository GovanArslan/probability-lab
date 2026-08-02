import random

def init() -> dict[str, float]:
    return {f"{color} - {rank}" : random.random() for color in ["Shades", "Hearts", "Diamonds", "Clubs"] for rank in ["A", *range(2,11), "J", "Q", "K"]}

def shuffle(n: dict[str, float]) -> list[str]:
   return list(dict(sorted(n.items(), key=lambda item: item[1])).keys())

def show_deck(deck: list[str]):
    return deck


def draw_card(deck: list[str]) -> str:
    return deck[random.randint(0,52)]

print(draw_card(shuffle(init())))