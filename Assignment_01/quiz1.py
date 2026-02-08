n=list(map(int,input().split()))
k=list(map(int,input().split()))
l=[]
for i in range(n[1]):
    if i not in k:
        l.append(i)
l.reverse()
print(' '.join(map(str,l))) 
    