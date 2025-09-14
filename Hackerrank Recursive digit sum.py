# Hackerrank: Recursive digit sum
# https://www.hackerrank.com/challenges/recursive-digit-sum/problem



def super_digit(n: str, k: int) -> int:
    def digit_sum(num_str):
        return sum(int(ch) for ch in num_str)

    initial_sum = digit_sum(n) * k

    def recursive_super_digit(x):
        if x < 10:
            return x
        return recursive_super_digit(sum(int(ch) for ch in str(x)))

    return recursive_super_digit(initial_sum)

print(super_digit("148", 3))  
print(super_digit("9875", 4)) 
print(super_digit("123", 3))  
