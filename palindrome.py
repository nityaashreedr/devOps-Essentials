import re


def is_palindrome(text: str) -> bool:
    # Remove non-alphanumeric characters and convert to lowercase
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", str(text)).lower()

    # Compare the cleaned string with its reverse
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    user_input = input("Enter a word, phrase, or number: ")

    if is_palindrome(user_input):
        print(f"'{user_input}' is a palindrome.")
    else:
        print(f"'{user_input}' is not a palindrome.")
