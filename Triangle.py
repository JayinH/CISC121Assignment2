def merge(left, right):
    sorted_arr = []
    i = j = 0

    # Compare elements from both halves and append the smaller one
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            sorted_arr.append(left[i])
            i += 1
        else:
            sorted_arr.append(right[j])
            j += 1

    # Append any remaining elements from either half
    sorted_arr += left[i:]
    sorted_arr += right[j:]

    return sorted_arr

def merge_sort(arr):

    # Base case: an array with 0 or 1 elements is already sorted
    if len(arr) <= 1:
        return arr

    # Divide the array into two halves and recursively sort each half
    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    # Merge the two sorted halves
    return merge(left_half, right_half)

def solution(A):

    # Edge case: a triangle requires at least three elements
    if len(A) < 3:
        return 0

    # Sort the array so only consecutive triplets need to be examined
    sorted_A = merge_sort(A)

    # Check whether the sum of the two smaller sides exceeds the largest side
    for i in range(len(sorted_A) - 2):
        if sorted_A[i] + sorted_A[i + 1] > sorted_A[i + 2]:
            return 1

    # Return 0 if no valid triangular triplet exists
    return 0
