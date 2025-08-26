def read_and_modify_file():
    # Asking the user for the filename
    input_filename = input("Please enter the filename to read: ")
    output_filename = "modified_" + input_filename

    try:
        # Attempting to open the file for reading
        with open(input_filename, 'r') as file:
            content = file.read()
            # Modify the content (e.g., convert to uppercase)
            modified_content = content.upper()

        # Writing the modified content to a new file
        with open(output_filename, 'w') as new_file:
            new_file.write(modified_content)

        print(f"Modified content has been written to {output_filename}")

    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' does not exist.")
    except IOError:
        print(f"Error: The file '{input_filename}' cannot be read.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

read_and_modify_file()
