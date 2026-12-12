class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        mx1 = mx2 = 0
        for num in nums:
            num = abs(num)
            if num > mx1:
                mx2, mx1 = mx1, num
            elif num > mx2:
                mx2 = num
        return mx1 * mx2 * 10**5   