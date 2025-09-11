# Write a program to read the file data.txt and print its contents line by line.

def read_file(filename):
    with open(filename, 'r') as file:
        for item in file:
            file.read(item)

