""""Given a string, check if it is a palindrome."""
def is_palindrome(s):
    if s == s[::-1]:
        return True
    return False

print(is_palindrome("racecar"))  # True
print(is_palindrome("hello"))    # False