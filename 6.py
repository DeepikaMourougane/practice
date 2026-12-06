m = input()
l = "abcdefghijklmnopqrstuvwxyz"
k= ["2", "3", "4", "5", "6", "7", "8", "9"]
d = {}
for i in range(8):
    g = l[i*3:i*3+3]
    if i == 5 or i == 7:
        g = l[i*3:i*3+4]
    for j in range(len(g)):
        d[g[j]] = k[i] * (j+1)
r = []
tot = 0
prev = ""
for ch in m:
    if ch == " ":
        c = "0"
    else:
        c = d[ch]
    if prev != "" and prev == c[0]:
        tot += 2
    tot += len(c)
    r.append(c)
    prev = c[0]
print(" ".join(r))
print(tot)