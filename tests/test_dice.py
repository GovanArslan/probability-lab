from src.dice import roll_die

def test_rolling():
    for i in range(1000):
        assert 1 <= roll_die() <= 6