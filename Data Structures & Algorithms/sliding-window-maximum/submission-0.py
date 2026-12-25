from collections import deque
from typing import List

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        q = deque()  # Stores indices; values are strictly decreasing
        l = 0        # Left boundary of the sliding window

        for r in range(len(nums)):
            # 1. Remove smaller values from the back (they can never be the max)
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

            # 2. Remove the front element if it has slid out of the left boundary
            if l > q[0]:
                q.popleft()

            # 3. Once the first window of size k is formed, record the max
            if (r + 1) >= k:
                res.append(nums[q[0]])
                l += 1  # Slide the left boundary forward

        return res
