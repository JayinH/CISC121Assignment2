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

    # Sort the array to identify the smallest and largest values
    sorted_A = merge_sort(A)

    # Calculate the product of the three largest numbers
    product1 = sorted_A[-1] * sorted_A[-2] * sorted_A[-3]

    # Multiply the two smallest numbers by the largest, since two negatives can produce a large positive
    product2 = sorted_A[0] * sorted_A[1] * sorted_A[-1]

    # Return the larger of the two possible maximum products
    return max(product1, product2)
