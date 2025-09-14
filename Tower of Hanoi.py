# Tower of Hanoi
# https://www.geeksforgeeks.org/problems/tower-of-hanoi-1587115621/1



def count_moves(n: int) -> int:

    if n == 0:
        return 0

    return (1 << n) - 1   

if __name__ == "__main__":
    n = int(input())
    print(count_moves(n))
