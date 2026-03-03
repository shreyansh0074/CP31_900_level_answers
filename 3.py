t = int(input())
for _ in range(t):
    n,k,x = map(int, input().split())
    minsum = (k*(k+1))/2
    maxsum = (k*(2*n-k+1))/2
    
    if x >= minsum and x <= maxsum:
        print('yes')
    else:
        print('no')