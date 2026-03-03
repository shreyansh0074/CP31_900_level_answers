from collections import Counter

t = int(input())
for _ in range(t):
    n,k = map(int, input().split())
    s = input()
    freq = Counter(s)
    odd = sum(1 for c in freq.values() if c%2 == 1)
    need = max(0, odd-1)
    if k >= need :
        print("YES")
    else:
        print("NO")