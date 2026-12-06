def is_pal(s):
    l = 0
    r = len(s) - 1
    while(l < r):
        if(s[l] != s[r]):
            return False
        l += 1
        r -= 1
    return True


t = int(input())
for _ in range(t):
    n = int(input())
    km = 0
    while(1):
        n = (n + 1) % 1000000
        km += 1
        s = str(n).zfill(6)
        if(is_pal(s)):
            print(s, km)
            break
