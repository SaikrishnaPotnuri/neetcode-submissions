class Solution:

    def encode(self, strs: List[str]) -> str:
        s="".join(f"{len(i)}${i}" for i in strs)
        return s
    def decode(self, s: str) -> List[str]:
        i=0
        l=[]
        while i<len(s):
            j=i
            while s[j]!="$":
                j+=1
            le=int(s[i:j])
            l.append(s[j+1:le+1+j])
            i=le+1+j
        return l
