# Part 1: Writing the list of names to a file
names = ["Alice", "Mxolisi", "Sabelo", "Tatenda", "Namata"]

# Use 'with' to open the file in write mode ('w')
with open("names.txt", "w") as file:
    # Iterate through the list and write each name on a new line
    for name in names:
        file.write(name + "\n")

print("Successfully wrote names to names.txt")
print("-" * 30)

# Part 2: Reading the names from the file and printing them
print("Reading names from names.txt:")

# Use 'with' to open the file in read mode ('r')
with open("names.txt", "r") as file:
    # Iterate through each line in the file
    for line in file:
        # The .strip() method removes leading/trailing whitespace, including the newline character
        print(line.strip())