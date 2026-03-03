t = int(input())
for _ in range(t):
    a, b = map(int, input().split())
    
    if a == b:
        print(0, 0)
        continue
    
    d = abs(a - b)
    r = a % d
    m = min(r, d - r) 
    print(d, m)