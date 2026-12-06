n = int(input())
a = list(map(int, input().split()))
total = sum(a)
if(total % n != 0):
    print(-1)
else:
    target = total // n
    extra = 0
    moves = 0
    for i in range(n - 1):
        extra += a[i] - target
        moves += abs(extra)
    print(moves)
