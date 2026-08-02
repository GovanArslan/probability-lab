import random

def random_point() -> tuple[float, float]: 
    return [random.random(), random.random()]

def inside_circle(point: tuple[float, float]) -> bool:
    return (point[0] ** 2 + point[1] ** 2) <= 1

def estimate_pi(n: int) -> float:
    inside = 0
    for i in range(n):
        if inside_circle(random_point()):
            inside += 1
    return 4 * inside / n

keren = [100, 1000, 10000, 100000, 1000000]
for i in keren:
    print(estimate_pi(i))