s = input().strip()
need = len(set(s))
count = {}
have = 0
l = 0
best = len(s) + 1
best_l = 0
for r in range(len(s)):
    count[s[r]] = count.get(s[r], 0) + 1
    if(count[s[r]] == 1):
        have += 1
    while(have == need):
        if(r - l + 1 < best):
            best = r - l + 1
            best_l = l
        count[s[l]] -= 1
        if(count[s[l]] == 0):
            have -= 1
        l += 1

print(best, best_l + 1)
print(s[best_l:best_l + best])
