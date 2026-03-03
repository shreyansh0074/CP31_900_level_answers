t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    if n == 1:
        print(0)
        continue

    ans = a[-1] - a[0]
    ans = max(ans, max(a[1:]) - a[0])
    ans = max(ans, a[-1] - min(a[:-1]))
    for i in range(n - 1):
        ans = max(ans, a[i] - a[i + 1])

    print(ans)