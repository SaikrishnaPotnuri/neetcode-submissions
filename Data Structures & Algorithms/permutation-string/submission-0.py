class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_count = [0] * 26
        s2_count = [0] * 26

        # Count frequencies for s1 and the initial window in s2
        for i in range(len(s1)):
            s1_count[ord(s1[i]) - ord('a')] += 1
            s2_count[ord(s2[i]) - ord('a')] += 1

        if s1_count == s2_count:
            return True

        # Slide the window across the rest of s2
        l = 0
        for r in range(len(s1), len(s2)):
            # Add right character to window
            s2_count[ord(s2[r]) - ord('a')] += 1
            # Remove left character from window
            s2_count[ord(s2[l]) - ord('a')] -= 1
            l += 1

            if s1_count == s2_count:
                return True

        return False
