t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    seg,i = 0,0
    
    while i < n:
        if a[i] != 0:
            seg += 1
            while i < n and a[i] != 0:
                i += 1
        else:
            i += 1
    if seg == 0:
        print(0)
    elif seg == 1:
        print(1)
    else:
        print(2)