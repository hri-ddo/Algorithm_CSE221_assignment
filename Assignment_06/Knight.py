import sys
from collections import deque

def solve():
    # 1. Fast I/O
    input = sys.stdin.read
    data = input().split()
    
    if not data:
        return

    N = int(data[0])
    x1, y1 = int(data[1]), int(data[2])
    x2, y2 = int(data[3]), int(data[4])
    
    # 0-indexed adjustment
    sx, sy = x1 - 1, y1 - 1
    tx, ty = x2 - 1, y2 - 1

    # Base case: Already there
    if sx == tx and sy == ty:
        print(0)
        return

    # 2. Setup 1D Flat Array for Speed
    # Flatten coordinates: index = x * N + y
    start_node = sx * N + sy
    target_node = tx * N + ty
    
    # Visited Array:
    # 0 = Unvisited
    # > 0: Distance from Start + 1
    # < 0: -(Distance from Target + 1)
    # Using a flat list is much faster than a dict or 2D list
    visited = [0] * (N * N)
    
    visited[start_node] = 1       # Start (dist 0 -> stores 1)
    visited[target_node] = -1     # Target (dist 0 -> stores -1)

    # 3. Bidirectional Queues
    q_fwd = deque([start_node])
    q_bwd = deque([target_node])

    # Pre-calculated move offsets (flattened)
    # We calculate the delta for the 1D index directly, but we must check boundaries carefully.
    # To avoid complex 1D boundary checks, we will unpack (x,y) inside the loop.
    # It's slightly slower than pure 1D math but prevents wrapping errors safely.
    moves = [
        (1, 2), (1, -2), (-1, 2), (-1, -2),
        (2, 1), (2, -1), (-2, 1), (-2, -1)
    ]

    while q_fwd and q_bwd:
        # Always expand the smaller queue to keep the search balanced
        if len(q_fwd) <= len(q_bwd):
            current_q = q_fwd
            direction = 1 # Extending from Start
        else:
            current_q = q_bwd
            direction = -1 # Extending from Target
        
        curr = current_q.popleft()
        curr_val = visited[curr]
        
        # Calculate distance: if curr_val is 5, dist is 4. If -5, dist is 4.
        curr_dist = abs(curr_val) - 1
        
        # Fast Unpack
        cx, cy = divmod(curr, N)
        
        for dx, dy in moves:
            nx, ny = cx + dx, cy + dy
            
            # Boundary Check
            if 0 <= nx < N and 0 <= ny < N:
                neighbor = nx * N + ny
                neighbor_val = visited[neighbor]
                
                if neighbor_val == 0:
                    # Not visited yet: Mark it and add to queue
                    if direction == 1:
                        visited[neighbor] = curr_val + 1
                    else:
                        visited[neighbor] = curr_val - 1
                    current_q.append(neighbor)
                
                elif (direction == 1 and neighbor_val < 0) or (direction == -1 and neighbor_val > 0):
                    # Collision detected!
                    # neighbor_val is from the OTHER direction.
                    # Total distance = curr_dist + 1 + (dist_of_neighbor)
                    other_dist = abs(neighbor_val) - 1
                    print(curr_dist + 1 + other_dist)
                    return

    # If queues empty and no meeting point found
    print(-1)

if __name__ == '__main__':
    solve()