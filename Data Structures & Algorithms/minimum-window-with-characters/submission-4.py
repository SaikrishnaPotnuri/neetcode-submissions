class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s)<len(t) or t=="":
            return ""
        ct,w={},{}
        for i in t:
            ct[i]=1+ct.get(i,0)
        l=0
        need=len(ct)
        have=0
        rl=float("infinity")
        re=[-1,-1]
        for r in range(len(s)):
            c=s[r]
            w[c]=w.get(c,0)+1
            if c in ct and ct[c]==w[c]:
                have+=1
            while have==need:
                if (r-l+1)<rl:
                    re=[l,r]
                    rl=r-l+1
                w[s[l]]-=1
                if s[l] in ct and w[s[l]]<ct[s[l]]:
                    have-=1
                l+=1
        l,r=re
        return s[l:r+1] if rl!=float("infinity") else ""


