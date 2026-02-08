n=int(input())
x,y=map(int,input().split())
count=0
moves=[]
for i in range (x-1,x+2):
    for j in range (y-1,y+2):
        if (i>=1 and j>=1 and i<=n and j<=n):
            count+=1
            moves.append((i,j))
print(count-1)
moves.sort()
for move in moves:
    if move != (x, y):
        print(move[0], move[1])
        