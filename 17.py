t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    a.sort()
    k,cur = 1,1
    for i in range(1, n):
        if a[i] == a[i-1]:
            cur += 1
            k = max(k, cur)
        else:
            cur = 1

    ops = 0
    while k < n:
        ops += 1              
        add = min(k, n - k)   
        ops += add
        k += add

    print(ops)
