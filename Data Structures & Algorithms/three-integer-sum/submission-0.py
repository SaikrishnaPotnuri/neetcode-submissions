class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()  # Step 1: Sort so Two Pointers works
        res = []
        
        for i in range(len(nums) - 2):
            # Step 3a: Skip duplicate first numbers
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            # Step 2: Exact same Two Pointers from Two Sum II
            l = i + 1
            r = len(nums) - 1
            
            while l < r:
                total = nums[i] + nums[l] + nums[r]
                if total < 0:
                    l += 1
                elif total > 0:
                    r -= 1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    # Step 3b: Skip duplicate second numbers
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                        
        return res
