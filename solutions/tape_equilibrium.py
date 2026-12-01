def solution(A):
    N = len(A)
    total_sum = sum(A)
    left_sum = 0
    min_difference = float('inf')

    # Check every possible split of the array
    for i in range(N - 1):
        left_sum += A[i]
        right_sum = total_sum - left_sum

        difference = abs(left_sum - right_sum)

        # Update the minimum difference
        if difference < min_difference:
            min_difference = difference

    return min_difference