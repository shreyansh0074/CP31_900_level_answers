t = int(input())
for _ in range(t):
    s = input().strip()
    c0 = s.count('0')
    c1 = s.count('1')
    mvs = min(c0, c1)
    if mvs % 2 == 1:
        print("DA")
    else:
        print("NET")