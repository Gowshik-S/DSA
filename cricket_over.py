balls = input().split()
over = 1
legal = 0
runs = 0
total = 0
wk = 0
for b in balls:
    if(b == "W"):
        wk += 1
        legal += 1
    elif(b == "Wd" or b == "Nb"):
        runs += 1
        total += 1
    else:
        runs += int(b)
        total += int(b)
        legal += 1

    if(legal == 6):
        print(f"Over {over}: {runs} runs, Score {total}/{wk}")
        over += 1
        legal = 0
        runs = 0

if(legal > 0):
    print(f"Over {over} ({legal} balls): {runs} runs, Score {total}/{wk}")
