import random as r

def f(m): return max(min(row) for row in m)

for desc, gen in [
    ("0..1", lambda: r.uniform(0, 1)),
    ("-10..10", lambda: r.randint(-10, 10)),
    ("0..20", lambda: r.randint(0, 20)),
    ("-10.0..10.0", lambda: r.uniform(-10, 10))
]:
    m = [[gen() for _ in range(4)] for _ in range(3)]
    print(f"{desc}: {f(m)}")
