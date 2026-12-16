class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        l=[[] for i in range(len(nums)+1)]
        x=[]
        for i,j in Counter(nums).items():
            l[j].append(i)
        for i in range(len(l)-1,0,-1):
            for j in l[i]:
                x.append(j)
                if len(x)==k:
                    return x
