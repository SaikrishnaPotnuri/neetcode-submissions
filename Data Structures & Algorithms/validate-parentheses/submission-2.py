class Solution:
    def isValid(self, s: str) -> bool:
        l=[]
        c={')':'(',']':'[','}':'{'}
        for i in s:
            if i in c:
                if l and l[-1]==c[i]:
                    l.pop()
                else:
                    return False
            else:
                l.append(i)
        return len(l)==0
