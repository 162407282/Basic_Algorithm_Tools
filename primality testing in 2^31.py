n=50000
i=5
a=[2,3]
while i<=n:
    flag=True
    s=i**0.5+1
    for j in a:
        if i%j==0:
            flag=False
            break
        if j>s:
            break
    if flag:
        a.append(i)
    i+=2

count = int(input())
for i in range(count):
    temp = int(input())
    if temp < 2:
            print("No")
            continue
    flag = True
    for j in a:
        if j>=temp:
            break
        if temp%j==0:
            flag = False
            break
    if flag:
        print("Yes")
    else:
        print("No")
