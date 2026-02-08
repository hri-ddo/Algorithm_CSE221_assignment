import sys
from math import gcd

def solve():
    # Read N and Q (fast input reading)
    try:
        # ... (Input parsing code for N, Q, and queries) ...
        # (Assuming the input reading correctly populates N, Q, and queries list)
        input_data = sys.stdin.read().split()
        if not input_data:
            return
        
        iterator = iter(input_data)
        N = int(next(iterator))
        Q = int(next(iterator))
        queries = []
        for _ in range(Q):
            X = int(next(iterator))
            K = int(next(iterator))
            queries.append((X, K))
            
    except StopIteration:
        return
    except Exception:
        return

    # --- 1. Graph Construction (O(N^2 logN)) ---
    
    # Adjacency list for 1-based indexing
    adj_list = [[] for _ in range(N + 1)]

    # Connect nodes i and j if gcd(i, j) = 1 (coprime)
    for i in range(1, N + 1):
        for j in range(i + 1, N + 1):
            if gcd(i, j) == 1:
                adj_list[i].append(j)
                adj_list[j].append(i)

    # --- 2. Query Processing (O(Q)) ---

    results = []
    
    for X, K in queries:
        neighbors = adj_list[X]
        target_index = K - 1 # K is 1-based, list is 0-based
        
        if target_index < len(neighbors):
            # The list is already sorted by the construction loop
            results.append(str(neighbors[target_index]))
        else:
            # Fewer than K neighbors exist
            results.append("-1")

    sys.stdout.write('\n'.join(results) + '\n')

if __name__ == "__main__":
    solve()