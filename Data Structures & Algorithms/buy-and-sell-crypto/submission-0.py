class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest = float('inf')
        maximum = 0

        for i in range(len(prices)):
            maximum = max(prices[i] - lowest, maximum)
            lowest = min(lowest, prices[i])
        
        return maximum

        