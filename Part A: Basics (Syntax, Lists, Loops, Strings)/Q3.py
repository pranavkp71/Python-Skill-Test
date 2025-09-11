# Count how many vowels are in the string "programming is fun".

sentence =  "programming is fun"

vowels = "aeiou"
count = 0

for i in sentence:
    if i in vowels:
        count += 1

print(f"Total vowels: {count}")


