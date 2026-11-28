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

    # Sort the array so pointer movements can predictably increase or decrease the sum
    sorted_A = merge_sort(A)

    # Initialize two pointers at opposite ends of the sorted array
    first_num = 0
    second_num = len(sorted_A) - 1
    smallest_sum = float('inf')

    # Allow the pointers to meet because the same element can be selected twice
    while first_num <= second_num:

        # Calculate the current sum and update the smallest absolute sum found so far
        current_sum = sorted_A[first_num] + sorted_A[second_num]
        smallest_sum = min(smallest_sum, abs(current_sum))

        # Move the left pointer right to increase a negative sum towards zero
        if current_sum < 0:
            first_num += 1

        # Move the right pointer left to decrease a positive sum towards zero
        elif current_sum > 0:
            second_num -= 1

        # Return immediately if the sum is zero, since no smaller absolute sum is possible
        else:
            return 0

    return smallest_sum
