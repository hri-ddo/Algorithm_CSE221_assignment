import sys
from collections import deque

# Maximum limit for t as per problem statement (1 <= t <= 5000)
# We add a small buffer for safety.
MAX_LIMIT = 5005

# Adjacency list to store the graph
# adj[i] will contain a list of numbers reachable from i in one step
adj = [[] for _ in range(MAX_LIMIT)]

def precompute_transitions():
    """
    Builds the graph by finding prime factors for every number
    and adding valid transitions.
    """
    for i in range(2, MAX_LIMIT):
        temp = i
        factors = set()
        
        # --- Find Prime Factors of i ---
        d = 2
        # Trial division up to sqrt(i)
        while d * d <= temp:
            if temp % d == 0:
                factors.add(d)
                while temp % d == 0:
                    temp //= d
            d += 1
        # If any prime factor remains greater than 1
        if temp > 1:
            factors.add(temp)
            
        # --- Create Edges ---
        for p in factors:
            # Condition: x must be a prime factor of A, excluding 1 and A itself.
            if p != i:  # If p == i, it means i is prime, so no valid move exists.
                next_val = i + p
                if next_val < MAX_LIMIT:
                    adj[i].append(next_val)

def solve():
    # 1. Precompute graph once
    precompute_transitions()
    
    # 2. Read all input efficiently
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    iterator = iter(input_data)
    try:
        num_test_cases = int(next(iterator))
    except StopIteration:
        return

    # 3. Process each test case
    for _ in range(num_test_cases):
        try:
            s = int(next(iterator))
            t = int(next(iterator))
        except StopIteration:
            break

        if s == t:
            print(0)
            continue
        if s > t:
            print(-1)
            continue

        # --- BFS Implementation ---
        # visited array stores distance; -1 means unvisited
        visited = [-1] * (MAX_LIMIT)
        visited[s] = 0
        queue = deque([s])
        
        found = False
        
        while queue:
            u = queue.popleft()
            
            if u == t:
                found = True
                break
            
            # Optimization: If we already passed t, no need to explore further from here
            # (since we only add positive integers, values only increase)
            if u > t:
                continue
                
            for v in adj[u]:
                # We only care about numbers <= t
                if v <= t and visited[v] == -1:
                    visited[v] = visited[u] + 1
                    queue.append(v)
                    
                    # Early exit if we hit the target immediately
                    if v == t:
                        found = True
                        break
            
            if found:
                break
        
        print(visited[t])

if __name__ == "__main__":
    solve()