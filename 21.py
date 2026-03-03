t = int(input())
tars = ["00", "25", "50", "75"]

for _ in range(t):
    s = input().strip()
    n = len(s)
    ans = 10**9
    for tar in tars:
        pos2, pos1 = -1,-1
        for i in range(n-1, -1, -1):
            if s[i] == tar[1]:
                pos2 = i
                break

        if pos2 == -1:
            continue

        for j in range(pos2-1, -1, -1):
            if s[j] == tar[0]:
                pos1 = j
                break

        if pos1 == -1:
            continue

        delete = (n-1-pos2) + (pos2-pos1-1)
        ans = min(ans, delete)

    print(ans)