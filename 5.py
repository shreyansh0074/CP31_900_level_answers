t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int,input().split()))
    s = 0

    for x in a:
        s ^= x
        
    if s == 0:
        print(1)
        print(1, n)
        continue

    if n % 2 == 0:
        print(2)
        print(1, n)
        print(1, n)
    else:
        print(4)
        print(1, n)
        print(1, n-1)
        print(n-1, n)
        print(1, n)
        