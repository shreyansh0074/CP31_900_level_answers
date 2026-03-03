t = int(input())
for _ in range(t):
    a, b = map(int, input().split())
    xK, yK = map(int, input().split())
    xQ, yQ = map(int, input().split())

    moves = set([
        (a,b),(a,-b),(-a,b),(-a,-b),
        (b,a),(b,-a),(-b,a),(-b,-a)
    ])

    AK ,AQ = set(), set()

    for dx, dy in moves:
        AK.add((xK + dx, yK + dy))

    for dx, dy in moves:
        AQ.add((xQ + dx, yQ + dy))

    ans = len(AK & AQ)
    print(ans)