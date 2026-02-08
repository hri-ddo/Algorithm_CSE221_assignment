import sys

# Setting a reasonable recursion limit is generally good practice 
# even though we use an iterative approach, as it might be useful elsewhere.
# sys.setrecursionlimit(200005) 
# However, for an iterative approach, this line is not strictly needed.

def solve():
    # Use fast input/output
    try:
        # Read R (rows) and H (columns)
        line = sys.stdin.readline()
        if not line:
            return
        R, H = map(int, line.split())
    except Exception:
        return

    # Read the grid
    grid = []
    for _ in range(R):
        try:
            grid.append(sys.stdin.readline().strip())
        except Exception:
            # Handle incomplete input gracefully
            break
            
    # Check if the grid was fully read
    if len(grid) != R:
        return

    # Visited array to keep track of processed cells
    # False: not visited, True: visited
    visited = [[False] * H for _ in range(R)]
    
    # Directions for movement: (dr, dc)
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]  # Right, Left, Down, Up

    max_diamonds = 0

    # 1. Iterate through every cell in the grid
    for r in range(R):
        for c in range(H):
            # Check for a new starting point (unvisited and not an obstacle)
            if not visited[r][c] and grid[r][c] != '#':
                
                # Start a new connected component search
                current_diamonds = 0
                
                # Stack for Iterative DFS (stores (row, col) tuples)
                stack = [(r, c)]
                visited[r][c] = True
                
                # Initial check for the diamond at the starting cell
                if grid[r][c] == 'D':
                    current_diamonds += 1
                
                # 2. Perform DFS for the connected component
                while stack:
                    cr, cc = stack.pop()  # Current row and column
                    
                    # Explore all four neighbors
                    for dr, dc in directions:
                        nr, nc = cr + dr, cc + dc
                        
                        # Check bounds
                        if 0 <= nr < R and 0 <= nc < H:
                            # Check if the neighbor is valid (not visited and not an obstacle)
                            if not visited[nr][nc] and grid[nr][nc] != '#':
                                
                                # Mark as visited and push to stack
                                visited[nr][nc] = True
                                stack.append((nr, nc))
                                
                                # 3. Count the diamond if present
                                if grid[nr][nc] == 'D':
                                    current_diamonds += 1
                
                # 4. Update the overall maximum
                max_diamonds = max(max_diamonds, current_diamonds)

    # 5. Output the result
    sys.stdout.write(str(max_diamonds) + '\n')

# Execute the solution
solve()