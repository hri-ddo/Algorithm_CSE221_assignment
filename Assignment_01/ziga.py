def arrange_zigzag(arr):
    """
    Arrange array in zigzag pattern where each element (except first and last)
    is either greater than or less than both its neighbors.
    Time Complexity: O(N^2) as required
    
    Args:
        arr: List of integers to arrange
    
    Returns:
        List of integers in zigzag arrangement
    """
    n = len(arr)
    arr.sort()  # Sort the array first
    
    result = []
    left = 0
    right = n - 1
    
    # Alternate between taking from left (small) and right (large)
    # This creates the zigzag pattern
    for i in range(n):
        if i % 2 == 0:
            result.append(arr[left])
            left += 1
        else:
            result.append(arr[right])
            right -= 1
    
    return result


def solve_from_file():
    """Read from inp2.txt and write to output file"""
    with open('inp2.txt', 'r') as f:
        n = int(f.readline().strip())
        arr = list(map(int, f.readline().strip().split()))
    
    result = arrange_zigzag(arr)
    
    # Write output (replace 00000000 with your ID)
    with open('00000000.out', 'w') as f:
        f.write(' '.join(map(str, result)))


# Test with sample inputs
if __name__ == "__main__":
    # Test case 1
    arr1 = [4, 2, 1, 5, 3]
    print("Input 1:", arr1)
    print("Output 1:", arrange_zigzag(arr1))
    print()
    
    # Test case 2
    arr2 = [2, 4, 3, 10]
    print("Input 2:", arr2)
    print("Output 2:", arrange_zigzag(arr2))
    print()
    
    # Test case 3
    arr3 = [9, 6, 400000, 2, 12, 300000, 5, 7, 1, 15, 13]
    print("Input 3:", arr3)
    print("Output 3:", arrange_zigzag(arr3))
    
    # Uncomment to solve from file:
    # solve_from_file()