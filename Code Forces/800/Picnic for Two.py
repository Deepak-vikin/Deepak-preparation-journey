t=int(input())
for _ in range(t):
    l,a,b=map(int,input().split())
    lst1=set()
    lst2=set()
    for i in range(l):
        lst1.add((i*a)%l)
    for i in range(l):
        lst2.add((i*b)%l)
    count=0
    for i in lst1:
        if i in lst2:
            count+=1
    print(count)
    