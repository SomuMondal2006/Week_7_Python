# Count substrings with exactly K distinct characters
# https://www.geeksforgeeks.org/problems/count-number-of-substrings4528/1



def count_substrings_with_k_distinct(s: str, k: int) -> int:
    def atMostK(s, k):
        freq = {}
        left = 0
        count = 0
        
        for right in range(len(s)):

            freq[s[right]] = freq.get(s[right], 0) + 1

            while len(freq) > k:
                freq[s[left]] -= 1
                if freq[s[left]] == 0:
                    del freq[s[left]]
                left += 1

            count += (right - left + 1)
        
        return count

    return atMostK(s, k) - atMostK(s, k - 1)

print(count_substrings_with_k_distinct("abc", 2))  
print(count_substrings_with_k_distinct("aba", 2))  
print(count_substrings_with_k_distinct("aa", 1))   
