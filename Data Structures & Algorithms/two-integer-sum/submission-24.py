class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        c={}
        for i,j in enumerate(nums):
            c[j]=i
        for i in range(len(nums)):
            k=target-nums[i]
            if k in c and c[k]!=i:
                return [i,c[k]]