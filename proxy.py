n = int(input())
a = list(map(int, input().split()))
seen = set()
proxy = 0
for i in a:
    if(i < 1 or i > n or i in seen):
        proxy += 1
    else:
        seen.add(i)

absent = []
for i in range(1, n + 1):
    if(i not in seen):
        absent.append(str(i))

if(absent):
    print("Absent:", " ".join(absent))
else:
    print("Absent: none")
print("Proxy:", proxy)
