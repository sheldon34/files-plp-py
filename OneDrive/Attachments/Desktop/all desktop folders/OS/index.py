try:
    # Read the contents of input.txt
    with open("input.txt", "r") as file:
        content = file.read()
    
    # Count the number of words in the file
    word_count = len(content.split())
    
    # Convert all text to uppercase
    uppercase_content = content.upper()
    
    # Write the processed text and word count to output.txt
    with open("output.txt", "w") as output_file:
        output_file.write(f"PROCESSED TEXT:\n")
        output_file.write(f"{uppercase_content}\n\n")
        output_file.write(f"WORD COUNT: {word_count}")
    
    # Print success message
    print(f"Success! File processed and saved to output.txt")
    print(f"Word count: {word_count} words")
    
except FileNotFoundError:
    print("Error: input.txt file not found!")
except Exception as e:
    print(f"An error occurred: {e}")
