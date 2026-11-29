from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c=Counter(nums)
        l=[[]for i in range(len(nums)+1)]
        for i,j in c.items():
            l[j].append(i)
        x=[]
        for i in range(len(l)-1,0,-1):
            for o in l[i]:
                x.append(o)
                if len(x)==k:
                    return x
        