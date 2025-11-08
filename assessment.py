# 06_file_io_and_exceptions.py
# Demonstrates basic file read/write and a simple exception handling example.

def write_file(path="sample.txt"):
    content = [
        "This is a sample file.",
        "It contains multiple lines.",
        "Good for practicing file I/O."
    ]
    with open(path, "w", encoding="utf-8") as f:
        for line in content:
            f.write(line + "\n")
    print(f"Wrote {len(content)} lines to {path}")

def read_file(path="sample.txt"):
    try:
        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()
        print(f"Read {len(lines)} lines from {path}:")
        for i, line in enumerate(lines, start=1):
            print(f"{i}: {line.rstrip()}")
    except FileNotFoundError:
        print(f"File not found: {path}")

def exceptions_demo():
    print("\nExceptions demo (division):")
    try:
        x = int(input("Enter numerator (integer): "))
        y = int(input("Enter denominator (integer): "))
        result = x / y
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    except ValueError:
        print("Please enter valid integers.")
    else:
        print("Result:", result)
    finally:
        print("This runs whether or not an exception occurred.")

if __name__ == "__main__":
    print("=== FILE I/O & EXCEPTIONS ===")
    write_file()
    read_file()
    exceptions_demo()
