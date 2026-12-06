b = input().split()
tot = 0
w = 0
r = 0
l = 0
o = 1
for i in b:
    if i == "Wd" or i == "Nb":
        r += 1
        tot += 1
    elif i == "W":
        w += 1
        l += 1
    else:
        r += int(i)
        tot += int(i)
        l += 1
    if l == 6:
        print("Over", str(o) + ":", r,
              "runs, Score", str(tot) + "/" + str(w))
        o += 1
        r = 0
        l = 0
if l > 0:
    print("Over", str(o), "(" + str(l), "balls):",
          runs, "runs, Score", str(tot) + "/" + str(w))