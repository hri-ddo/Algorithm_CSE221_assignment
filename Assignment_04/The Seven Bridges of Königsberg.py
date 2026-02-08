import sys

def solve():
    # Use fast I/O for large inputs
    input_data = sys.stdin.read().split()
    
    if not input_data:
        return

    iterator = iter(input_data)
    
    try:
        n = int(next(iterator))
        m = int(next(iterator))
    except StopIteration:
        return

    # If there are no edges (M=0), and the graph is connected (implied N=1),
    # technically 0 edges means 0 odd degrees -> YES.
    if m == 0:
        print("YES")
        return

    # Parse the two lines of edge endpoints
    # The first M integers are the 'u' endpoints
    u_nodes = []
    for _ in range(m):
        u_nodes.append(int(next(iterator)))
        
    # The next M integers are the 'v' endpoints
    v_nodes = []
    for _ in range(m):
        v_nodes.append(int(next(iterator)))

    # Calculate degrees
    # We use size N + 1 to accommodate 1-based indexing
    degree = [0] * (n + 1)

    for i in range(m):
        u = u_nodes[i]
        v = v_nodes[i]
        degree[u] += 1
        degree[v] += 1

    # Count nodes with odd degrees
    odd_count = 0
    for i in range(1, n + 1):
        if degree[i] % 2 != 0:
            odd_count += 1

    # Check Eulerian Path conditions
    if odd_count == 0 or odd_count == 2:
        print("YES")
    else:
        print("NO")

if __name__ == "__main__":
    solve()