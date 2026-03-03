t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    k = a.count(1)
    z = a.count(0)

    print(k * (2**z))