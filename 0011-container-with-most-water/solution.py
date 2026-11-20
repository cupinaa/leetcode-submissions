class Solution:
    def maxArea(self, height: list[int]) -> int:
        max_water = 0
        l =  0
        r = len(height) - 1
        while r > l:
            water = min(height[r], height[l]) * (r - l)
            if max_water < water:
                max_water = water
            if height[r] < height[l]:
                r -= 1
            else:
                l += 1
        return max_water
        
