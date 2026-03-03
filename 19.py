t = int(input())
for _ in range(t):
    x,n = map(int, input().split())
    
    r = n % 4
    if x % 2 == 0:  
        if r == 1:
            x -= n
        elif r == 2:
            x += 1
        elif r == 3:
            x += n + 1
    else:  
        if r == 1:
            x += n
        elif r == 2:
            x -= 1
        elif r == 3:
            x -= n + 1

    print(x)