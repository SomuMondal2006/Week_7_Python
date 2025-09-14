# Factorial using recursion
# https://www.geeksforgeeks.org/problems/factorial5739/1



def factorial(n: int) -> int:
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


if __name__ == "__main__":

    n = int(input())

    print(factorial(n))
