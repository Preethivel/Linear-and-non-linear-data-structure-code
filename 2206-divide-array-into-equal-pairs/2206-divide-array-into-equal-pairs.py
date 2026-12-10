class Solution:
    def divideArray(self, nums: list[int]) -> bool:
        for i in nums:
            if nums.count(i)%2!=0:
                return False
        return True
        