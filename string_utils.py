def reverse_string(s):
    """Return the reverse of the input string."""
    return s[::-1]

def is_palindrome(s):
    """Check if string s is a palindrome."""
    s = s.lower()
    return s == s[::-1]

def count_vowels(s):
    """Count the number of vowels in the string."""
    vowels = "aeiou"
    return sum(1 for char in s.lower() if char in vowels)
