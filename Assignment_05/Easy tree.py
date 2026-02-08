from collections import defaultdict, deque

def calculate_subtree_sizes(n, r, graph):
    """
    Calculate subtree sizes using iterative DFS with two passes.
    """
    # First pass: establish parent-child relationships using BFS
    parent = [-1] * (n + 1)
    children = [[] for _ in range(n + 1)]
    visited = [False] * (n + 1)
    
    queue = deque([r])
    visited[r] = True
    
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if not visited[neighbor]:
                visited[neighbor] = True
                parent[neighbor] = node
                children[node].append(neighbor)
                queue.append(neighbor)
    
    # Second pass: calculate subtree sizes using post-order traversal
    subtree_size = [0] * (n + 1)
    stack = [(r, False)]  # (node, processed)
    
    while stack:
        node, processed = stack.pop()
        
        if processed:
            # All children have been processed, now calculate this node's size
            subtree_size[node] = 1
            for child in children[node]:
                subtree_size[node] += subtree_size[child]
        else:
            # Mark this node to be processed after its children
            stack.append((node, True))
            # Push all children to be processed first
            for child in children[node]:
                stack.append((child, False))
    
    return subtree_size

def solve():
    # Read input
    n, r = map(int, input().split())
    
    # Build adjacency list (undirected tree)
    graph = defaultdict(list)
    for _ in range(n - 1):
        u, v = map(int, input().split())
        graph[u].append(v)
        graph[v].append(u)
    
    # Calculate subtree sizes
    subtree_size = calculate_subtree_sizes(n, r, graph)
    
    # Process queries
    q = int(input())
    for _ in range(q):
        x = int(input())
        print(subtree_size[x])

solve()