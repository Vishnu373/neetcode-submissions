class Solution:
    def minWindow(self, s: str, t: str) -> str:
        """
        Edge case:
        if t is empty, return ""

        create 2 hashmaps:
        - count_t -> string t characters and it's frequency
        - window -> characters from s which are also in t, with the frequency of it from s.

        Fill up count_t by iterating through t.

        Sliding window approach.
        left = 0
        have = 0, need = len(count_t)
        resLen = float("infinity"), res = [-1, 1]
        Iterate through the string s (right = 0), for each character,
        - add the character and it's frequency to window
        - check if it is count_t and it's frequency match
            - if yes, have += 1
            - while have == need {
                - if current_window_length < resLen:
                    - res = current_window [left: right]
                    - resLen = current_window_length
                - pop from the window's left // shrink the window 
                - check if the popped character was in count_t
                    - have -= 1
                - left += 1 // shifting the window left by 1 index
            }

        - return res (final substring)
        """

        if t == "":
            return ""

        count_t, window = {}, {}

        for ch in t:
            count_t[ch] = 1 + count_t.get(ch, 0)

        left = 0
        have, need = 0, len(count_t)
        res, res_len = [-1, -1], float("infinity")

        for right in range(len(s)):
            ch = s[right]
            window[ch] = 1 + window.get(ch, 0)

            if ch in count_t and window[ch] == count_t[ch]:
                have += 1

            while have == need:
                if (right - left + 1) < res_len:
                    res = [left, right]
                    res_len = right - left + 1

                window[s[left]] -= 1
                if s[left] in count_t and window[s[left]] < count_t[s[left]]:
                    have -= 1
                left += 1
            
        left, right = res
        return s[left: right + 1] if res_len != float("infinity") else ""