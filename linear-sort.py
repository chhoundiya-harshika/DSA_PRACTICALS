def counting_sort(arr):
    if not arr:
        return arr

    # Find the maximum value to determine the range
    max_val = max(arr)
    count = [0] * (max_val + 1)

    # Store the count of each element
    for num in arr:
        count[num] += 1

    # Rebuild the sorted array
    sorted_arr = []
    for num, freq in enumerate(count):
        sorted_arr.extend([num] * freq)

    return sorted_arr

# Example usage
data = [4, 2, 2, 8, 3, 3, 1]
print("Sorted array:", counting_sort(data))
