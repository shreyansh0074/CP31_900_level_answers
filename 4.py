t = int(input())
for _ in range(t):
    a, b, n = map(int, input().split())
    xs = list(map(int, input().split()))
    ans = b
    for x in xs:
        ans += min(x, a - 1)

    print(ans)
    