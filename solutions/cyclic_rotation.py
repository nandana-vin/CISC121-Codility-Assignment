def solution(A, K):
    N = len(A)

    # Check if the array is empty
    if N == 0:
        return A

    K = K % N
    B = [0] * N

    # Rotate each element to its new position
    for i in range(N):
        position = (i + K) % N
        B[position] = A[i]

    return B