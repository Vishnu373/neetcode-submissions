class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        - Sliding window + hashmap
        - left = 0, right will be the iterating variable, longest = 0 (length of the longest substring)
        - hashmap {key: character, value: it's frequency}


        Iterate through the string:
        - Fill up the hashmap
        - find the amount of replacements that can be done.
            - check if the replacement count <= k.
            - length(current_window) - most_freq[hashmap] <= k.
                - if yes, remove the element from hashmap
                - increment left pointer
            - else
                - compare the length(current_window) and longest
        
        - return longest
        """

        freq = {}
        longest = 0
        left = 0

        for right in range(len(s)):
            freq[s[right]] = 1 + freq.get(s[right], 0)

            while (right - left + 1) - max(freq.values()) > k:
                freq[s[left]] -= 1
                left += 1

            longest = max(longest, right - left + 1)

        return longest







