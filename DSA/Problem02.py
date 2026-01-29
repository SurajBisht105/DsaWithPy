# Check if a String is a Palindrome, Ignoring Case

def is_palindrome_ignore_case(s):
    processed_string=' '.join(char.lower() for char in s if char.isalnim())
    return processed_string == processed_string[: :-1]
print(is_palindrome_ignore_case("racecar"))