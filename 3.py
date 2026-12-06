t=int(input())
for j in range(t):
    n=int(input())
    x=n
    while True:
        x=(x+1)%1000000
        s=str(x)
        while len(s)<6:
            s="0"+s
        c=0
        for i in range(3):
            if s[i]==s[5-i]:
                c+=1
        if c==3:
            print(s,x-n if x>n else 1000000-n+x)
            break