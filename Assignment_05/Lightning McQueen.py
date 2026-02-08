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
    # DFS traversal from a given source node to target node minimum edges
    def dfs_min_edge(self, start,terget):
        visited = [False] * self.V
        stack = Stack()
        stack.push((start, 0))  # (node, depth)
        while not stack.isEmpty():
            node, depth = stack.pop()
            if not visited[node]:
                visited[node] = True
                if node == terget:
                    return depth
                for nei in reversed(self.adj[node]):
                    if not visited[nei]:
                        stack.push((nei, depth + 1))
        return -1
    
        
        
