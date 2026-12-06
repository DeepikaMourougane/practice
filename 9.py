n = int(input())
a = list(map(int, input().split()))
s = []
proxy = 0
for x in a:
    if x < 1 or x > n or x in s:
        proxy += 1
    else:
        s.append(x)
absent = []
for i in range(1, n+1):
    if i not in s:
        absent.append(str(i))
if len(absent) == 0:
    print("Absent: none")
else:
    print("Absent:", " ".join(absent))
print("Proxy:", proxy)