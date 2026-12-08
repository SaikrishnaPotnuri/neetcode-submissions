class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        b=0
        s=1
        t=0
        while s<len(prices):
            if prices[b]<prices[s]:
                p=prices[s]-prices[b]
                t=max(t,p)
            else:
                b=s
            s+=1
        return t
