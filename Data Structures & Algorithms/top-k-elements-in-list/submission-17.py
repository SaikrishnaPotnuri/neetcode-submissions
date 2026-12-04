from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c=Counter(nums)
        l=[[] for i in range(len(nums)+1)]
        for i,j in c.items():
            l[j].append(i)
        x=[]
        for i in range(len(l)-1,0,-1):
            for j in l[i]:
                x.append(j)
                if len(x)==k:
                    return x


