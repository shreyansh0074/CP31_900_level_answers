t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    ans = a[0]
    for x in a[1:]:
        ans &= x

    print(ans)