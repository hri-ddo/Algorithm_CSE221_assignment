import collections
import sys

# Increase recursion limit for deep DFS/potential deep BFS on large graphs
# Although BFS is iterative, it's good practice for graph problems
# sys.setrecursionlimit(2000)

def solve():
    # Read N (players) and M (tackles)
    try:
        # Fast input reading
        input_data = sys.stdin.read().split()
        if not input_data:
            return
        
        N = int(input_data[0])
        M = int(input_data[1])
    except EOFError:
        return
    except Exception:
        # Handle cases where N, M might be missing or malformed
        return

    # Build the adjacency list for the graph
    adj = collections.defaultdict(list)
    input_idx = 2
    for _ in range(M):
        u = int(input_data[input_idx])
        v = int(input_data[input_idx+1])
        input_idx += 2
        
        # Undirected edge for a tackle (R-H or H-R)
        adj[u].append(v)
        adj[v].append(u)

    # color array: 0 = uncolored, 1 = color 1 (e.g., Robot), 2 = color 2 (e.g., Human)
    color = [0] * (N + 1)
    
    # Stores the total maximum possible size of one set (R or H)
    max_total_count = 0

    # Iterate through all players (nodes) to handle disconnected components
    for start_node in range(1, N + 1):
        if color[start_node] == 0:
            # New connected component found

            is_bipartite = True
            
            # Counters for the two color sets within this component
            count_color_1 = 0
            count_color_2 = 0
            
            # List of nodes in the current component
            component_nodes = []
            
            # BFS Queue
            queue = collections.deque([start_node])
            color[start_node] = 1 # Start coloring with color 1
            count_color_1 += 1
            component_nodes.append(start_node)

            while queue:
                u = queue.popleft()
                current_color = color[u]
                
                for v in adj[u]:
                    if color[v] == 0:
                        # Neighbor v is uncolored: color it with the opposite color
                        component_nodes.append(v)
                        if current_color == 1:
                            color[v] = 2
                            count_color_2 += 1
                        else:
                            color[v] = 1
                            count_color_1 += 1
                        queue.append(v)
                    elif color[v] == current_color:
                        # Conflict! Found an edge between two nodes of the same color.
                        # The component is not bipartite (contains an odd cycle).
                        is_bipartite = False
                        # We can break the inner loop as soon as a conflict is found
                        # but we must finish traversing the component to color all nodes
                        # and get the component size if we haven't tracked it yet.
                        # The current BFS structure ensures we'll eventually color all.
                        # For efficiency, we can stop the BFS for this component once
                        # the size is determined, but let's keep it simple.
            
            # --- Contribution to max_total_count ---
            if is_bipartite:
                # If bipartite, the max possible number of Robots (or Humans)
                # is the size of the larger partition set.
                max_total_count += max(count_color_1, count_color_2)
            else:
                # If NOT bipartite (odd cycle):
                # The players in this component cannot be partitioned into two sets 
                # that satisfy the R-H/H-R rule (an odd cycle means a set must contain
                # an edge within itself). To maximize the "possible" set size,
                # the entire component size is taken as the maximum, which assumes
                # all players in this component are of the maximum set (R or H).
                # Total players in component = sum of two counts from coloring attempt.
                max_total_count += count_color_1 + count_color_2
                
    print(max_total_count)

if __name__ == "__main__":
    solve()