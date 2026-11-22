class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack = []
        max_area = 0
        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                area = height * (i - index)
                max_area = max(max_area, area)
                start = index
            stack.append((start, h))
        for s in stack:
            area = s[1] * (len(heights) - s[0])
            max_area = max(max_area, area)

        return max_area

