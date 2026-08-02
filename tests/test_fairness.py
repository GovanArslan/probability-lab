from src.dice import roll_die
import math

def test_fairness_dice():
    counts = {
    1: 0,
    2: 0,
    3: 0,
    4: 0,
    5: 0,
    6: 0
    }
    for i in range(60000):
        counts[roll_die()] += 1
    for k, v in counts.items():
        assert 9500 <= v <= 10500
    