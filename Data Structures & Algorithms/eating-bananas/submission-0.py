class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lower = 1
        higher = max(piles)
        lowest_so_far = 0

        import math
        while lower <= higher:
            print(lowest_so_far)
            middle = (lower + higher) // 2
            try_h = 0
            for i in piles:
                try_h += math.ceil(i / middle)
            if try_h <= h:
                lowest_so_far = middle
                higher = middle - 1
            else:
                lower = middle + 1
        
        return lowest_so_far




