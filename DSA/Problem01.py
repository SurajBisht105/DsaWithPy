# Reverse a String Without Using Built-in functions


def reverse_string(s):
    reversed_str = ""
    for i in range(len(s) - 1, -1, -1):
        reversed_str += s[i]
        return reversed_str
string = "Hello"
reversed_string = reverse_string(string)
print("Original string:", string)
print("Reversed string:", reversed_string)