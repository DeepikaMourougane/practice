s = input()
count = 0
maxcount = 0
start = 0
beststart = 0
for i in range(len(s)):
    if s[i] == '0':
        if count == 0:
            start = i + 1
        count += 1
        if count > maxcount:
            maxcount = count
            beststart = start
    else:
        count = 0
if maxcount == 0:
    print("ALL LIT")
else:
    print(maxcount, beststart)