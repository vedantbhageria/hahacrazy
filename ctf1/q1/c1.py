import string
from collections import Counter

ALPHABET = string.ascii_lowercase

def load_ciphertext(filename="ciphertext.txt"):

    with open(filename, "r") as f:
        return f.read()


def show_frequency(ciphertext):

    f = Counter(c for c in ciphertext.lower() if c in ALPHABET)
    for key, freq in sorted(f.items(), key=lambda k: k[1], reverse= True):
        print(f"{key}: {freq}")

    
def show_mapping(mapping):
    
    print("\nCurrent mapping:")
    print("----------------")

    for c in ALPHABET:
        print(f"{c} -> {mapping[c]}")


def decrypt(ciphertext, mapping):

    plaintext = ""
    for c in ciphertext:
        if c.lower() in mapping:
            sub = mapping[c.lower()]
            plaintext += sub.upper() if c.isupper() else sub
        else:
            plaintext += c
    return plaintext
        
def set_mapping(mapping, cipher_char, plain_char):
    """
    Map one ciphertext character to one plaintext character.
    """
    cipher_char = cipher_char.lower()
    plain_char = plain_char.lower()

    if cipher_char not in ALPHABET:
        print("Invalid ciphertext character.")
        return

    if plain_char not in ALPHABET:
        print("Invalid plaintext character.")
        return

    mapping[cipher_char] = plain_char


def reset_mapping():
    """
    map every ciphertext letter to itself.
    """
    return {letter: letter for letter in ALPHABET}


def main():
    ciphertext = load_ciphertext()
    mapping = reset_mapping()
    show_frequency(ciphertext)
    print("\nInitial plaintext:")
    print("------------------")
    print(decrypt(ciphertext, mapping))

    while True:
        print("\nOptions:")
        print("  1. Show plaintext")
        print("  2. Show frequency")
        print("  3. Show mapping")
        print("  4. Set mapping")
        print("  5. Quit")
        choice = input("\nChoice: ").strip()

        if choice == "1":
            print("\nCurrent plaintext:")
            print("------------------")
            print(decrypt(ciphertext, mapping))

        elif choice == "2":

            show_frequency(ciphertext)

        elif choice == "3":

            show_mapping(mapping)

        elif choice == "4":

            cipher_char = input(
                "Ciphertext character: "
            ).strip()

            plain_char = input(
                "Plaintext character: "
            ).strip()

            set_mapping(mapping, cipher_char, plain_char)

        elif choice == "5":
            print("Exiting.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()


