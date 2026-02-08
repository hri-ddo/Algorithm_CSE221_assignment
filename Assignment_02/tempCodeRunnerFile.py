N,k=list(map(int,input().split()))
a=list(map(int,input().split()))
max_len=0
current_len=0
for i in range(N):
    if a[i]<=k:
        current_len+=1
        max_len=max(max_len,current_len)
    else:
        current_len=0
print(max_len)