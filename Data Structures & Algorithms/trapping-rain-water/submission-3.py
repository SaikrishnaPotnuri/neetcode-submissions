class Solution:
    def trap(self, height: List[int]) -> int:
        l=0
        r=len(height)-1
        lm=0
        rm=0
        t=0
        while l<r:
            lm=max(lm,height[l])
            rm=max(rm,height[r])
            if lm<rm:
                t+=lm-height[l]
                l+=1
            else:
                t+=rm-height[r]
                r-=1
        return t