# Write a function that takes a list of numbers and returns the maximum number without using max().


def max_number(N):
    M = sorted(N)
    length = len(M)
    print(M[length - 1])

N = [2, 7, 3, 8, 5]

max_number(N)


