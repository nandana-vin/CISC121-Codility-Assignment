def solution(A):
    result = 0

    # Find the unpaired element using XOR
    for element in A:
        result = result ^ element

    return result