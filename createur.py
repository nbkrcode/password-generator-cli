import secrets, string, argparse

def generate_password(length=12, use_special=True, use_numbers=True):
    characters = string.ascii_letters
    if use_special:
        characters += string.punctuation
    if use_numbers:
        characters += string.digits

    password = ''.join(secrets.choice(characters) for _ in range(length))
    return password

def main():
    parser=argparse.ArgumentParser(description="Generate a secure password.")
    parser.add_argument("-l", "--length", type=int, default=12, help="Length of the password (default: 12)")
    parser.add_argument("-s", "--special", action="store_false", help="Exclude special characters in the password")
    parser.add_argument("-n", "--numbers", action="store_false", help="Exclude numbers in the password")
    args = parser.parse_args()

    password = generate_password(
        length=args.length,
        use_special=args.special,
        use_numbers=args.numbers
    )
    print("Generated password:", password)

if __name__ == "__main__":
    main()