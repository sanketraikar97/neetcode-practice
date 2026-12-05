class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        import math
        def minSpeed(piles,mid,h):
            total_hrs = 0
            for pile in piles:
                hrs = (pile+mid-1)//mid
                total_hrs+=hrs
                if total_hrs>h:
                    return False
            return True

        low = math.ceil(sum(piles)/h)
        high = max(piles)
        while low<=high:
            mid = low+(high-low)//2
            if minSpeed(piles,mid,h) == True:
                min_speed = mid
                high=mid-1
            else:
                low=mid+1
        return min_speed