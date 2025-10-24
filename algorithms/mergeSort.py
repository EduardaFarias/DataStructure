def merge_sort(arr):
    """Sorts a list using the merge sort algorithm."""
    if len(arr) <= 1:
        return arr

    # Divide the array into two halves
    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    # Merge the sorted halves
    return merge(left_half, right_half)


def merge(left, right):
    """Merges two sorted lists into a single sorted list."""
    merged = []
    i = j = 0

    # Compare elements from both halves and merge them in order
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # Append remaining elements (if any)
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

sample = [38, 27, 43, 3, 9, 82, 10]
print("Original list:", sample)
sorted_list = merge_sort(sample)
print("Sorted list:", sorted_list)