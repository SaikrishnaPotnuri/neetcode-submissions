class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        count = [0] * 128
        left = 0
        max_len = 0

        for right, char in enumerate(s):
            idx = ord(char)
            count[idx] += 1

            while count[idx] > 1:
                count[ord(s[left])] -= 1
                left += 1

            max_len = max(max_len, right - left + 1)

        return max_len
