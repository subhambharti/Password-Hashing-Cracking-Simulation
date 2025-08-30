import hashlib

def crack_password(hash_to_crack, wordlist_file):
    try:
        with open(wordlist_file, "r", encoding="utf-8") as file:
            for word in file:
                word = word.strip()
                hashed_word = hashlib.md5(word.encode()).hexdigest()  # Change to sha256, sha512 if needed
                if hashed_word == hash_to_crack:
                    print(f"Password found: {word}")
                    return
        print("Password not found in wordlist.")
    except FileNotFoundError:
        print("Wordlist file not found.")

if __name__ == "__main__":
    hash_input = input("Enter the hashed password: ")
    wordlist_path = input("Enter the path to the wordlist file: ")
    crack_password(hash_input, C:\Users\SUBHAM\OneDrive\Desktop\HackHive\wordlist.txt)

