# Write a function that takes a list of numbers and returns the maximum number without using max().


def max_number(N):
    max_value = N[0]
    for n in N:
        if n > max_value:
            max_value = n
    return max_value

N = [2, 7, 3, 8, 5]

print(max_number(N))


