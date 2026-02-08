
class Stack:
    def __init__(self):
        self.items = []
    def isEmpty(self):
        return self.items == []
    def push(self, item):
        self.items.append(item)
    def pop(self):
        return self.items.pop()
    def peek(self):
        return self.items[-1]
    def size(self):
        return len(self.items)
class Graph:
    def __init__(self,V):
        self.V = V
        self.adj = [[] for _ in range(V)]
    def addEdge(self,u,v):
        self.adj[u].append(v)
        self.adj[v].append(u)
    def dfs(self, v,u):
        visited = [False] * self.V
        stack = Stack()
        stack.push(v)
        order = []
        while not stack.isEmpty():
            node = stack.pop()
            if not visited[node]:
                visited[node] = True
                order.append(node)
                for nei in reversed(self.adj[node]):
                    if not visited[nei]:
                        stack.push(nei)
        return order
N,M=map(int,input().split())
g=Graph(N)
U=list(map(int,input().split()))
V=list(map(int,input().split()))
for i in range(M):
    g.addEdge(U[i]-1,V[i]-1)
result=g.dfs(0,0)    
print(*(x+1 for x in result))
        
        
        