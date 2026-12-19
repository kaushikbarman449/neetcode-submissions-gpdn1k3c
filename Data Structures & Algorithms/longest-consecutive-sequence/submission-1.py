class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_len = 0
        nums_set = set(nums)
        for num in nums:
            sqCount = 1
            if (num - 1) not in nums_set:
                while (num + 1) in nums_set:
                    sqCount += 1
                    num += 1
                max_len = max(max_len, sqCount)
        
        return max_len