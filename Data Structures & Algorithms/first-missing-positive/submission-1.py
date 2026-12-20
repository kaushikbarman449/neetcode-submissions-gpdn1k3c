class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        i = 0

        while (i + 1) in nums:
            i += 1
        
        return i + 1