def insertion_sort_descending(arr):
    """
    Sorts an array into monotonically decreasing order using Insertion Sort.

    Args:
        arr (list): List of numbers to be sorted

    Returns:
        list: The sorted list in descending order
    """
    # Work on a copy to avoid modifying original if needed
    sorted_arr = arr.copy()
    for i in range(1, len(sorted_arr)):
        key = sorted_arr[i]
        j = i - 1

        # Move elements that are smaller than key to the right
        # (for descending order)
        while j >= 0 and sorted_arr[j] < key:
            sorted_arr[j + 1] = sorted_arr[j]
            j -= 1

        sorted_arr[j + 1] = key

    return sorted_arr

# Test the algorithm
if __name__ == "__main__":
    # Sample test arrays
    test_arrays = [
        [31, 41, 59, 26, 41, 58],
        [5, 2, 4, 6, 1, 3],
        [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
        [1, 3, 2, 5, 4],
        []
    ]
    print("Insertion Sort - Monotonically Decreasing Order\n")
    for idx, arr in enumerate(test_arrays):
        print(f"Test {idx+1}:")
        print(f"Original: {arr}")
        sorted_arr = insertion_sort_descending(arr)
        print(f"Sorted (Descending): {sorted_arr}")
        print("-" * 50)
