class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low,high = 1,max(piles)
        ans = 0
        
        while low <= high:
            eat_rate = (low+high)//2
            hours = 0
            for pile in piles:
                hours += (pile+eat_rate-1)//eat_rate
            if hours <= h:
                ans = eat_rate
                high = eat_rate-1
            else:
                low = eat_rate+1
        return ans