# Palindrome check using recursion
# https://www.geeksforgeeks.org/problems/palindrome-string0817/1



def is_palindrome(s: str) -> bool:
    return s == s[::-1]

if __name__ == "__main__":
    s = input().strip()
    print(str(is_palindrome(s)).lower())
