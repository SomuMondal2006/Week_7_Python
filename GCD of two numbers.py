# GCD of two numbers
# https://www.geeksforgeeks.org/problems/gcd-of-two-numbers3459/1



def gcd(a: int, b: int) -> int:
    while b != 0:
        a, b = b, a % b
    return a

if __name__ == "__main__":
    a, b = map(int, input().split())
    print(gcd(a, b))
