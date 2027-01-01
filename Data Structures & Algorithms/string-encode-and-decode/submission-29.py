class Solution:

    def encode(self, strs: List[str]) -> str:
        s="".join(f"{len(i)}%{i}" for i in strs)
        return s
    def decode(self, s: str) -> List[str]:
        x=[]
        i=0
        while i<len(s):
            j=i
            while s[j]!="%":
                j+=1
            le=int(s[i:j])
            x.append(s[j+1:j+1+le])
            i=le+j+1
        return x
