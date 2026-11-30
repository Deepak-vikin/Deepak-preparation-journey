t=int(input())
for _ in range(t):
    n,k,p=map(int,input().split())
    rate=list(map(int,input().split()))
    fresh=0
    total=0
    sample_k=k
    rate.sort()
    for i in range(n):
        if k!=0:
            fresh+=rate[i]
            k-=1
        if k==0:
            total+=max(fresh,p)
            fresh=0
            k=sample_k
    if k!=0:
        total+=fresh
    print(total)
    