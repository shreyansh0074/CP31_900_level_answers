t = int(input())
for _ in range(t):
    n, x = map(int, input().split())
    arr = list(map(int, input().split()))
    total = sum(arr)
    minB = (total + x - 1) // x
    maxB = 0
    for num in arr:
        maxB += (num + x - 1) // x
    
    print(minB, maxB)