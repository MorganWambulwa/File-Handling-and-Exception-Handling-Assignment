try:
    with open("input.txt", "r") as infile:
        content = infile.read()

    modified_content = content.upper()
    with open("output.txt", "w") as outfile:
        outfile.write(modified_content)

    print("File read and written successfully.")
except FileNotFoundError:
    print("Error: input.txt not found. Make sure it exists in the script folder.")
except IOError:
    print("Error: Cannot read/write the file.")