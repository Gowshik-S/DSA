n, b = map(int, input().split())
a = list(map(int, input().split()))
count = {0: 1}
first = {0: 0}
run = 0
streaks = 0
longest = 0
for i in range(1, n + 1):
    run += a[i - 1]
    need = run - b
    if(need in count):
        streaks += count[need]
        if(i - first[need] > longest):
            longest = i - first[need]
    count[run] = count.get(run, 0) + 1
    if(run not in first):
        first[run] = i

if(streaks == 0):
    print("NO STREAK")
else:
    print(streaks, longest)
