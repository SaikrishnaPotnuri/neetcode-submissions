class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        c=[0]*128
        l=0
        m=0
        for r,ch in enumerate(s):
            i=ord(ch)
            c[i]+=1
            while c[i]>1:
                c[ord(s[l])]-=1
                l+=1
            m=max(m,r-l+1)
        return m
