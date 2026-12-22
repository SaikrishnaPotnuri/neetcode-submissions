class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        l=[[]for i in range(len(nums)+1)]
        for i,j in Counter(nums).items():
            l[j].append(i)
        x=[]
        for i in range(len(l)-1,0,-1):
            for m in l[i]:
                x.append(m)
                if len(x)==k:
                    return x
