def possible(A, B):
    for i in range(len(A)):
        if A[i] < B[i]:
            return False
        if A[i] > B[i]:
            break
    for i in range(len(A)-1, -1, -1):
        if A[i] < B[i]:
            return False
        if A[i] > B[i]:
            break
    return True


def find_swipe_sequence(A, B):
    sequence = []
    for i in range(len(A)):
        if A[i] < B[i]:
            sequence.append(('R', i, i))
            A[i] = B[i]
        elif A[i] > B[i]:
            break
    for i in range(len(A)-1, -1, -1):
        if A[i] < B[i]:
            sequence.append(('L', i, i))
            A[i] = B[i]
        elif A[i] > B[i]:
            break
    return sequence

N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))


if possible(A, B):
    print("YES")
    sequence = find_swipe_sequence(A, B)
    print(len(sequence))
    for swipe in sequence:
        print(*swipe)
else:
    print("NO")