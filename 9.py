from math import gcd
t = int(input())
for _ in range(t):
    n = int(input())
    p = list(map(int, input().split()))
    g = 0
    for i in range(n):
        if p[i] != i + 1:
            g = gcd(g, abs(p[i] - (i + 1)))

    print(g)