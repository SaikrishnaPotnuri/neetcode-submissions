class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d={}
        for i,j in enumerate(nums):
            d[j]=i
        for i in range(len(nums)):
            c=target-nums[i]
            if c in d and d[c]!=i:
                return [i,d[c]]
