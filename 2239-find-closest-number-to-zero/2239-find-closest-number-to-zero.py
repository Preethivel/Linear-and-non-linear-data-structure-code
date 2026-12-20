class Solution:
    def findClosestNumber(self, nums: list[int]) -> int:
        best = nums[0]
        for num in nums:
            if abs(num) < abs(best) or (abs(num) == abs(best) and num > best):
                best = num
        return best