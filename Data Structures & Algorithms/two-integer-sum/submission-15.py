class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        c=enumerate(nums)
        s={}
        for i,j in c:
            s[j]=i
        for i in range(len(nums)):
            c=target-nums[i]
            if c in s and i!=s[c]:
                return [i,s[c]]