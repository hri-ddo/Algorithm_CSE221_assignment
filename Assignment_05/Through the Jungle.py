from collections import deque, defaultdict

def bfs(graph, start, end, n):
    """
    BFS to find shortest path from start to end.
    Returns (distance, path) or (float('inf'), None) if no path exists.
    """
    if start == end:
        return (0, [start])
    
    visited = [False] * (n + 1)
    parent = [-1] * (n + 1)
    queue = deque([start])
    visited[start] = True
    
    while queue:
        node = queue.popleft()
        
        for neighbor in graph[node]:
            if not visited[neighbor]:
                visited[neighbor] = True
                parent[neighbor] = node
                queue.append(neighbor)
                
                if neighbor == end:
                    # Reconstruct path
                    path = []
                    current = end
                    while current != -1:
                        path.append(current)
                        current = parent[current]
                    path.reverse()
                    return (len(path) - 1, path)
    
    return (float('inf'), None)

def solve():
    # Read input
    n, m, s, d, k = map(int, input().split())
    
    # Build adjacency list
    graph = defaultdict(list)
    for _ in range(m):
        u, v = map(int, input().split())
        graph[u].append(v)
    
    # Special case: S = D = K
    if s == d == k:
        print(0)
        print(s)
        return
    
    # Special case: S = K (start at K, just go to D)
    if s == k:
        dist, path = bfs(graph, s, d, n)
        if dist == float('inf'):
            print(-1)
        else:
            print(dist)
            print(' '.join(map(str, path)))
        return
    
    # Special case: D = K (go from S to K which is D)
    if d == k:
        dist, path = bfs(graph, s, d, n)
        if dist == float('inf'):
            print(-1)
        else:
            print(dist)
            print(' '.join(map(str, path)))
        return
    
    # General case: Find S -> K -> D
    dist_sk, path_sk = bfs(graph, s, k, n)
    dist_kd, path_kd = bfs(graph, k, d, n)
    
    if dist_sk == float('inf') or dist_kd == float('inf'):
        print(-1)
        return
    
    # Combine paths (remove duplicate K node)
    total_dist = dist_sk + dist_kd
    combined_path = path_sk + path_kd[1:]  # Skip first element of path_kd as it's K
    
    print(total_dist)
    print(' '.join(map(str, combined_path)))

solve()