# Write a program that writes a list of strings into a text file called data.txt.

def write_list_to_file(filename, list):
    with open(filename, "w") as file:
        for item in list:
            file.write(item)
        print(f"List written to {filename}")

my_strings = ["Apple", "Banana", "Cherry", "Date", "Elderberry"]
write_list_to_file("data.txt", my_strings)