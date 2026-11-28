def solution(A):

    # Initialize two pointers at opposite ends of the already sorted array
    first_num = 0
    second_num = len(A) - 1
    distinct_count = 0

    while first_num <= second_num:

        # Identify the largest remaining absolute value by comparing the two endpoints
        current = max(abs(A[first_num]), abs(A[second_num]))
        distinct_count += 1

        # Move the left pointer past all occurrences of the current absolute value
        while first_num <= second_num and abs(A[first_num]) == current:
            first_num += 1

        # Move the right pointer past all occurrences of the same absolute value to avoid double-counting
        while first_num <= second_num and abs(A[second_num]) == current:
            second_num -= 1

    return distinct_count
