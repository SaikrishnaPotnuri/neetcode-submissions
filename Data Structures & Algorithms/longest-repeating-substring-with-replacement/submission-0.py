class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l=0
        ml=0
        mf=0
        c={}
        for i in range(len(s)):
            ch=s[i]
            c[ch]=c.get(ch,0)+1
            mf=max(mf,c[ch])
            while (i-l+1)-mf>k:
                c[s[l]]-=1
                l+=1
            ml=max(ml,i-l+1)
        return ml