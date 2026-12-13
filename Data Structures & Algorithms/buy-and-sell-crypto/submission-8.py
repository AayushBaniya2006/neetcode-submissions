class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ret = 0
        mins = prices[0] 
        for i in prices:
            if i < mins:
                mins = i 
            else: 
                ret = max(ret, i - mins)
                

        return ret