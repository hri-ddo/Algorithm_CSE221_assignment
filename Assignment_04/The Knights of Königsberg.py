import sys

def solve():
    # Fast input reading
    data = sys.stdin.read().split()
    if not data:
        return

    # N (rows), M (columns), K (knights)
    N = int(data[0])
    M = int(data[1])
    K = int(data[2])
    
    # Store coordinates (x, y) of placed knights. Set allows O(1) lookup.
    placed_knights = set()
    
    # The 8 possible (dx, dy) moves for a knight
    # (2, 1), (2, -1), (-2, 1), (-2, -1), (1, 2), (1, -2), (-1, 2), (-1, -2)
    knight_moves = [
        (2, 1), (2, -1), (-2, 1), (-2, -1),
        (1, 2), (1, -2), (-1, 2), (-1, -2)
    ]

    # The input list of knight positions starts at index 3
    input_index = 3 
    
    # Iterate through all K knights
    for _ in range(K):
        if input_index >= len(data):
            break
            
        x = int(data[input_index])
        y = int(data[input_index + 1])
        input_index += 2
        
        # Check the 8 possible squares the new knight (x, y) attacks
        for dx, dy in knight_moves:
            nx = x + dx
            ny = y + dy
            
            # Check if the attacked square (nx, ny) is within the board bounds
            # This check is usually necessary, but for this specific problem,
            # we only need to check if the attacked position is occupied.
            # However, for completeness and standard practice:
            if 1 <= nx <= N and 1 <= ny <= M:
                
                # Check if an existing knight occupies the attacked square
                if (nx, ny) in placed_knights:
                    # Found an attacking pair!
                    print("YES")
                    return
        
        # If the knight is safe, add its position to the set
        placed_knights.add((x, y))

    # If the loop completes without finding an attack
    print("NO")

if __name__ == "__main__":
    solve()