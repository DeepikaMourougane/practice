n = int(input())
a = list(map(int,input().split()))
count = 1
m= 1
start= 1
b= 1
for i in range(1, n):
    if a[i] > a[i-1]:
        count += 1
    else:
        count = 1
        start = i + 1

    if count > m:
        m = count
        b = start

print(m, b)