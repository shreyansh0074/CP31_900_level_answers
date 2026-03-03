t = int(input())
for _ in range(t):
    n, q = map(int, input().split())
    a = list(map(int, input().split()))
    pref = [0]
    for x in a:
        pref.append(pref[-1] + x)

    tsum = sum(a)
    for _ in range(q):
        l, r, k = map(int, input().split())
        osum = pref[r] - pref[l - 1]
        nsum = k * (r - l + 1)
        fsum = tsum - osum + nsum

        if fsum % 2 == 1:
            print("YES")
        else:
            print("NO")