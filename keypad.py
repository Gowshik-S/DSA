keys = ["abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
table = {" ": (0, 1)}
k = 2
for letters in keys:
    pos = 1
    for ch in letters:
        table[ch] = (k, pos)
        pos += 1
    k += 1

msg = input().lower()
presses = []
sec = 0
prev = -1
for ch in msg:
    key, cnt = table[ch]
    presses.append(str(key) * cnt)
    sec += cnt
    if(key == prev):
        sec += 2
    prev = key

print(" ".join(presses))
print(sec)
