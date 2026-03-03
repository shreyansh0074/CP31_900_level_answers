t = int(input())
for _ in range(t):
    n = int(input())
    s = input().strip()
    mx ,curr = 1,1
    
    for i in range(1, n):
        if s[i] == s[i-1]:
            curr += 1
        else:
            curr = 1
        mx = max(mx, curr)
    print(mx + 1)    
    