def solution(A):
    N = len(A)

    # Calculate the expected sum of all numbers
    expected_sum = (N + 1) * (N + 2) // 2

    actual_sum = 0

    # Calculate the sum of the given array
    for element in A:
        actual_sum += element

    # Find the missing number
    missing_number = expected_sum - actual_sum

    return missing_number