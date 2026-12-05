class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        area = 0
        l,r = [0]*n,[0]*n
        for i in range(n):
            l[i] = max(height[:i+1])
            r[i] = max(height[i:])
            area += max(0,(min(l[i],r[i])-height[i]))
        return area