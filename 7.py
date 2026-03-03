t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    a.sort()
    curr,best = 1,1       
             
    for i in range(1, n):
        if abs(a[i] - a[i-1]) <= k:
            curr += 1
        else:
            best = max(best, curr)
            curr = 1

    best = max(best, curr)  
    print(n - best)
    