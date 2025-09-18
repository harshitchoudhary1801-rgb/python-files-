# Step 1: Take user input and write it to output.txt
initial_data = input("Enter some text to write to the file: ")

with open("output.txt", "w") as file:
    file.write(initial_data + "\n")

print("Data written to output.txt.")

# Step 2: Append additional data to the same file
additional_data = input("Enter additional text to append to the file: ")

with open("output.txt", "a") as file:
    file.write(additional_data + "\n")

print("Additional data appended to output.txt.")

# Step 3: Read and display the final content of the file
print("\nFinal content of output.txt:")
with open("output.txt", "r") as file:
    content = file.read()
    print(content)
