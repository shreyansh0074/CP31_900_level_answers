t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    total = 0
    possible = True
    for i in range(n - 2, -1, -1):
        if a[i] < a[i + 1]:
            continue
        
        current = a[i]
        ops = 0
        
        while current >= a[i + 1] and current > 0:
            current //= 2
            ops += 1

        if current >= a[i + 1]:
            possible = False
            break
        
        total += ops
        a[i] = current
    
    if possible:
        print(total)
    else:
        print(-1)
