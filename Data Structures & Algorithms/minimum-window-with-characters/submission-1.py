from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        countT = Counter(t)
        window = Counter()

        have, need = 0, len(countT)  # Track unique characters satisfied
        res = [-1, -1]
        resLen = float("inf")
        l = 0

        for r, c in enumerate(s):
            window[c] += 1  # Add character to our window

            # Did we just reach the exact required count for 'c'?
            if c in countT and window[c] == countT[c]:
                have += 1

            # While our window has everything we need, shrink from the left
            while have == need:
                # 1. Save this window if it's the shortest so far
                if (r - l + 1) < resLen:
                    res = [l, r]
                    resLen = r - l + 1

                # 2. Remove the leftmost character from our window
                left_char = s[l]
                window[left_char] -= 1

                # Did removing left_char drop us below what 't' requires?
                if left_char in countT and window[left_char] < countT[left_char]:
                    have -= 1

                l += 1

        l, r = res
        return s[l : r + 1] if resLen != float("inf") else ""
