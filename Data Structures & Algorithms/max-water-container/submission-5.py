class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights)-1
        res = 0

        while l < r:
            cHeight = min(heights[l], heights[r])
            width = r - l
            res = max(res, cHeight * width)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return res
