class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d={}
        for i,j in enumerate(nums):
            d[j]=i
        for i in range(len(nums)):
            r= target-nums[i]
            if r in d and i!=d[r]:
                return [i,d[r]]
