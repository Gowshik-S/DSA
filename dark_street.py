s = input().strip()
best = 0
start = 0
run = 0
for i in range(len(s)):
    if(s[i] == "0"):
        run += 1
        if(run > best):
            best = run
            start = i - run + 2
    else:
        run = 0

if(best == 0):
    print("ALL LIT")
else:
    print(best, start)
