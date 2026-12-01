def solution(X, Y, D):
    distance = Y - X

    # Calculate the number of complete jumps
    jumps = distance // D

    # Add another jump if there is distance remaining
    if distance % D != 0:
        jumps += 1

    return jumps