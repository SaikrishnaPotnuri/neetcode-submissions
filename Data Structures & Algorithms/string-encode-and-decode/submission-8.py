class Solution:

    def encode(self, strs: List[str]) -> str:
        s="".join(f"{len(i)}#{i}" for i in strs)
        return s
    def decode(self, s: str) -> List[str]:
        i=0
        li=[]
        while i<len(s):
            j=i
            while s[j]!="#":
                j+=1
            le=int(s[i:j])
            li.append(s[j+1:le+j+1])
            i=le+j+1
        return li
