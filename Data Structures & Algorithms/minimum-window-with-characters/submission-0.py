from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        need_map = Counter(t)
        missing = len(t)  # Total characters still needed
        l = start = end = 0

        for r, char in enumerate(s, 1):
            if need_map[char] > 0:
                missing -= 1
            need_map[char] -= 1

            # When missing == 0, the window is valid. Try shrinking from left.
            if missing == 0:
                while l < r and need_map[s[l]] < 0:
                    need_map[s[l]] += 1
                    l += 1
                
                if end == 0 or r - l < end - start:
                    start, end = l, r
                
                # Move left pointer forward to look for the next valid window
                need_map[s[l]] += 1
                missing += 1
                l += 1

        return s[start:end]
