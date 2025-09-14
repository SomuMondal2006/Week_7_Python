# Power of number
# https://www.geeksforgeeks.org/problems/power-of-numbers-1587115620/1



def power_of_reverse(n: int) -> int:
    rev = int(str(n)[::-1])  

    return n ** rev


n = int(input())
print(power_of_reverse(n))
