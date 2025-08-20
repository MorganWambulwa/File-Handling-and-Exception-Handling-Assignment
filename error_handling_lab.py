filename = input("Enter the filename to read: ")

try:
    with open(filename, "r") as infile:
        content = infile.read()
    print("File read successfully!")
except FileNotFoundError:
    print(f"Error: The file '{filename}' does not exist.")
except IOError:
    print(f"Error: Cannot read the file '{filename}'.")