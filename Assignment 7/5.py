import heapq
import sys

def solve():
    # Use fast I/O for large constraints
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    it = iter(input_data)
    N = int(next(it))
    M = int(next(it))
    
    u_list = [int(next(it)) for _ in range(M)]
    v_list = [int(next(it)) for _ in range(M)]
    w_list = [int(next(it)) for _ in range(M)]
    
    # Build adjacency list: adj[u] = [(v, weight, parity)]
    adj = [[] for _ in range(N + 1)]
    for i in range(M):
        u, v, w = u_list[i], v_list[i], w_list[i]
        adj[u].append((v, w, w % 2))
        
    # dist[node][last_edge_parity]
    # last_edge_parity: 0 for even, 1 for odd, 2 for starting state
    dist = [[float('inf')] * 3 for _ in range(N + 1)]
    
    # Priority Queue stores (current_dist, current_node, last_parity)
    pq = [(0, 1, 2)]
    dist[1][2] = 0
    
    min_total_dist = float('inf')
    
    while pq:
        d, u, last_p = heapq.heappop(pq)
        
        if d > dist[u][last_p]:
            continue
            
        # If we reached the destination, check if it's the global minimum
        if u == N:
            min_total_dist = min(min_total_dist, d)
            # We don't break early because another parity might yield a shorter path
        
        for v, w, p in adj[u]:
            # Rule: Parity must alternate. 
            # If last_p was 2 (start), we can take any parity.
            if last_p == 2 or last_p != p:
                if d + w < dist[v][p]:
                    dist[v][p] = d + w
                    heapq.heappush(pq, (dist[v][p], v, p))
                    
    if min_total_dist == float('inf'):
        print("-1")
    else:
        print(min_total_dist)

if __name__ == "__main__":
    solve()