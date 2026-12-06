p = int(input())
n = int(input())
words = input().split()
said = set()
prev = ""
lost = False
for t in range(1, n + 1):
    w = words[t - 1].lower()
    player = (t - 1) % p + 1
    reason = ""
    if(len(w) < 3):
        reason = "TOO SHORT"
    elif(t > 1 and w[0] != prev[-1]):
        reason = "WRONG START"
    elif(w in said):
        reason = "REPEATED"

    if(reason):
        print(f"Player {player} loses at turn {t}: {reason}")
        lost = True
        break
    said.add(w)
    prev = w

if(not lost):
    longest = words[0]
    for w in words:
        if(len(w) > len(longest)):
            longest = w
    print("No one lost. Longest word:", longest)
