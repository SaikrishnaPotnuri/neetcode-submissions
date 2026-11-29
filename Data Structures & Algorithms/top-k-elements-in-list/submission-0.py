from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c=Counter(nums)
        d=[[]for i in range(len(nums)+1)]
        for i,j in c.items():
           d[j].append(i)
        x=[]
        for i in range(len(d)-1,0,-1):
            for b in d[i]:
                x.append(b)
                if len(x)==k:
                    return x
        
        