class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        r=[0]*len(temperatures)
        s=[]
        for i,j in enumerate(temperatures):
            while s and j>temperatures[s[-1]]:
                p=s.pop()
                r[p]=i-p
            s.append(i)
        return r