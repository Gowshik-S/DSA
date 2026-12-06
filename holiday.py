days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
week = ["Thursday", "Friday", "Saturday", "Sunday", "Monday", "Tuesday", "Wednesday"]

p = input().strip().split("/")
ok = len(p) == 2 and p[0].isdigit() and p[1].isdigit()
if(ok):
    d = int(p[0])
    m = int(p[1])
    ok = 1 <= m <= 12 and 1 <= d <= days[m - 1]

if(not ok):
    print("Invalid Date")
else:
    num = d
    for i in range(m - 1):
        num += days[i]
    wd = week[(num - 1) % 7]
    if(wd == "Saturday" or wd == "Sunday"):
        print(wd, "Day", num, "Holiday")
    else:
        print(wd, "Day", num, "Working")
