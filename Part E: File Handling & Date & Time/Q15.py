# Write a program that writes a list of strings into a text file called data.txt.

def write_list_to_file(filename, string_list):
    with open(filename, 'w') as file:
        for item in string_list:
            file.write(item + "\n")
    print(f"List successfully written to '{filename}'.")

my_strings = ["Apple", "Banana", "Cherry", "Date", "Elderberry"]
write_list_to_file("data.txt", my_strings)