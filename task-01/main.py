def min_max_values(arr):
    # Base case
    if len(arr) == 1:
        return arr[0], arr[0]
    
    if len(arr) == 2:
        return (arr[0], arr[1]) if arr[0] < arr[1] else (arr[1], arr[0])
    
    # Use recursion
    mid = len(arr) // 2
    min_left, max_left = min_max_values(arr[:mid])
    min_right, max_right = min_max_values(arr[mid:])
    
    # Merge results
    min = min_left if min_left < min_right else min_right
    max = max_left if max_left > max_right else max_right
    
    return min, max

print(min_max_values([7, 5, -1, 36, -27, 128, 15]))