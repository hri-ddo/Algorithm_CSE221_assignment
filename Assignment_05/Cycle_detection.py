import sys

# Standard input/output for performance
def solve_optimized():
    # Read N (nodes) and M (edges)
    try:
        line = sys.stdin.readline()
        if not line:
            return
        N, M = map(int, line.split())
    except Exception:
        return

    # 1. Build Adjacency List (1-indexed)
    adj = [[] for _ in range(N + 1)]
    for _ in range(M):
        try:
            u, v = map(int, sys.stdin.readline().split())
            adj[u].append(v)
        except Exception:
            break

    # State array to track the visit status of each node
    # 0: UNVISITED, 1: VISITING (on explicit stack), 2: VISITED (processed)
    state = [0] * (N + 1)
    
    # Global cycle flag
    has_cycle = False

    # --- Iterative DFS with Explicit Stack ---
    
    # We iterate over all nodes to cover disconnected components
    for start_node in range(1, N + 1):
        if state[start_node] == 0:  # If unvisited
            
            # Use a list as the explicit stack for DFS
            stack = [start_node]
            state[start_node] = 1  # Mark start node as VISITING

            while stack:
                u = stack[-1]  # Peek at the top of the stack (current node)
                
                # Check for an unvisited/visiting neighbor
                found_unvisited_neighbor = False
                for v in adj[u]:
                    if state[v] == 1:
                        # Cycle Detection: Found a back edge to a node on the stack!
                        has_cycle = True
                        print("YES")
                        return
                    
                    if state[v] == 0:
                        # Found an unvisited neighbor, push it to stack and continue DFS
                        state[v] = 1  # Mark as VISITING
                        stack.append(v)
                        found_unvisited_neighbor = True
                        break # Go to the next inner while loop iteration
                
                if not found_unvisited_neighbor:
                    # All neighbors of u are fully processed (state 2) or led to a cycle/dead end.
                    # Pop u and mark it as fully VISITED.
                    stack.pop()
                    state[u] = 2 # Mark as fully VISITED

    if not has_cycle:
        print("NO")

# Execute the optimized solution
solve_optimized()