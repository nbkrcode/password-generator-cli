# Password Generator (CLI)

A simple, fast, and highly secure command-line tool to generate passwords in Python.

## Features
* **Maximum Security**: Uses Python's native `secrets` module (designed for cryptography), rather than the standard `random` module.
* **Customizable**: Choose the exact length, and enable or disable numbers and special characters.
* **Ready to Use**: No external libraries required (100% standard Python).

## Usage

Open your terminal and run the script with Python:

```bash
# Generate a default password (12 characters, all included)
python generator.py

# Generate a 20-character password
python generator.py --length 20

# Generate a password without special characters and numbers (letters only)
python generator.py -l 16 --no-special --no-numbers

# Display the help menu
python generator.py --help
```