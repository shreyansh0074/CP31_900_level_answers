t = int(input())
for _ in range(t):
    s, t = input().split()
    need = {}
    for char in t:
        need[char] = need.get(char, 0) + 1
    
    res = ""
    for i in range(len(s) - 1, -1, -1):
        char = s[i]
        if char in need and need[char] > 0:
            res += char
            need[char] -= 1
            
    if res[::-1] == t:
        print("YES")
    else:
        print("NO")