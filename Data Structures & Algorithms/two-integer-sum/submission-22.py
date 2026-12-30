class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        c={}
        for i,j in enumerate(nums):
            c[j]=i
        for i in range(len(nums)):
            t=target-nums[i]
            if t in c and c[t]!=i:
                return [i,c[t]]
        