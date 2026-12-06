n = int(input())
a = list(map(int, input().split()))
best = 1
best_start = 1
run = 1
run_start = 1
for i in range(1, n):
    if(a[i] > a[i - 1]):
        run += 1
    else:
        run = 1
        run_start = i + 1
    if(run > best):
        best = run
        best_start = run_start

print(best, best_start)
