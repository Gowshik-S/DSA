n = int(input())
songs = input().split()
last = {}
l = 0
best = 0
best_l = 0
for r in range(n):
    s = songs[r].lower()
    if(s in last and last[s] >= l):
        l = last[s] + 1
    last[s] = r
    if(r - l + 1 > best):
        best = r - l + 1
        best_l = l

print(best)
print(" ".join(songs[best_l:best_l + best]))
