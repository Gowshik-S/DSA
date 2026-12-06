cap = int(input())
n = int(input())
w = list(map(int, input().split()))
total = 0
inside = 0
for i in w:
    if(total + i > cap):
        break
    total += i
    inside += 1

if(inside == n):
    print("ALL IN", total)
else:
    print(inside, total, "WAITING", n - inside)
