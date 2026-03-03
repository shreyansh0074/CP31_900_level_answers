t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    m = (n + 1) // 2
    step = n - m + 1
    idx = n * k - step
    ans = 0
    for _ in range(k):
        ans += a[idx]
        idx -= step
    
    print(ans)
    