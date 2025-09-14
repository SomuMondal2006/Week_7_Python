# Fibonacci series
# https://www.geeksforgeeks.org/problems/fibonacci-series-up-to-nth-term/0



MOD = 10**9 + 7

def Series(n: int):
    if n == 0:
        return [0]
    if n == 1:
        return [0, 1]
    
    fib = [0] * (n + 1)
    fib[0], fib[1] = 0, 1
    
    for i in range(2, n + 1):
        fib[i] = (fib[i - 1] + fib[i - 2]) % MOD
    
    return fib

if __name__ == "__main__":
    n = int(input())
    print(*Series(n))
