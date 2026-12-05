class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        area = 0
        for i in range(n):
            if i==0:
                left=[0]
            else:
                left = height[:i]
            if i==n-1:
                right=[0]
            else:
                right = height[i+1:]
            l = max(left)
            r = max(right)
            area += max(0,(min(l,r)-height[i]))
        return area