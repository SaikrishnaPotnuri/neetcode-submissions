class Solution:

    def encode(self, strs: List[str]) -> str:
        s="".join(f"{len(i)}%{i}" for i in strs)
        return s
    def decode(self, s: str) -> List[str]:
        l=0
        x=[]
        while l<len(s):
            r=l
            while s[r]!="%":
                r+=1
            le=int(s[l:r])
            x.append(s[r+1:le+r+1])
            l=le+r+1
        return x
