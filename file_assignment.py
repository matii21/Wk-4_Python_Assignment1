def file_read_write_challenge():
    """
    File Read & Write Challenge: 
    Reads input.txt, processes its content, and writes a modified version to output.txt
    """
    print("=" * 50)
    print("FILE READ & WRITE CHALLENGE")
    print("=" * 50)
    
    try:
        # Read the input file
        with open("input.txt", "r") as input_file:
            content = input_file.read()
        
        # Process the content
        word_count = len(content.split())
        uppercase_content = content.upper()
        
        # Write to output file
        with open("output.txt", "w") as output_file:
            output_file.write(f"Word count: {word_count}\n")
            output_file.write("-" * 30 + "\n")
            output_file.write(uppercase_content)
        
        # Success message
        print("✓ File processing completed successfully!")
        print(f"✓ Found {word_count} words in input.txt")
        print("✓ Modified content written to output.txt")
        
        # Show preview
        print("\nPreview of output.txt:")
        print("-" * 30)
        with open("output.txt", "r") as file:
            preview = file.read(200)
            print(preview + "..." if len(preview) == 200 else preview)
            
    except FileNotFoundError:
        print("✗ Error: input.txt not found. Please create it first.")
    except PermissionError:
        print("✗ Error: Permission denied to read/write files.")
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")

def error_handling_lab():
    """
    Error Handling Lab:
    Asks user for a filename and handles errors if it doesn't exist or can't be read
    """
    print("\n" + "=" * 50)
    print("ERROR HANDLING LAB")
    print("=" * 50)
    
    filename = input("Enter the name of the file to check: ").strip()
    
    try:
        # Try to open and read the file
        with open(filename, "r") as file:
            content = file.read()
        
        # If successful, display file info
        print(f"\n✓ File '{filename}' exists and is readable!")
        print(f"✓ Size: {len(content)} characters")
        print(f"✓ Lines: {len(content.splitlines())}")
        print(f"✓ Words: {len(content.split())}")
        
        # Show first line preview
        if content:
            first_line = content.split('\n')[0]
            preview = first_line[:50] + "..." if len(first_line) > 50 else first_line
            print(f"✓ First line: {preview}")
            
    except FileNotFoundError:
        print(f"✗ Error: The file '{filename}' was not found.")
    except PermissionError:
        print(f"✗ Error: Permission denied to read '{filename}'.")
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")

def create_sample_file():
    """
    Creates a sample input.txt file if it doesn't exist
    """
    sample_content = """This is a sample input file.
It contains multiple lines of text.
The program will process this file.
It will count words and convert text to uppercase.
Finally, it will write the results to output.txt."""
    
    try:
        with open("input.txt", "w") as file:
            file.write(sample_content)
        print("✓ Created sample input.txt file")
    except Exception as e:
        print(f"✗ Error creating sample file: {e}")

def main():
    """
    Main function to run the assignment program
    """
    print("FILE HANDLING AND EXCEPTION HANDLING ASSIGNMENT")
    print("Demonstrating file operations and error handling")
    
    # Check if input.txt exists, create it if not
    try:
        with open("input.txt", "r"):
            pass
    except FileNotFoundError:
        print("\ninput.txt not found. Creating a sample file...")
        create_sample_file()
    
    while True:
        print("\n" + "=" * 50)
        print("MAIN MENU")
        print("=" * 50)
        print("1. File Read & Write Challenge")
        print("2. Error Handling Lab")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == "1":
            file_read_write_challenge()
        elif choice == "2":
            error_handling_lab()
        elif choice == "3":
            print("Thank you for using the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()