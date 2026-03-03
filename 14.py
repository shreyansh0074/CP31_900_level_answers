t = int(input())
for _ in range(t):
    n = int(input())
    
    if n < 4 or n%2 == 1:
        print(-1)
    else:
        mn = (n+5)//6
        mx = n//4
        print(mn, mx)
