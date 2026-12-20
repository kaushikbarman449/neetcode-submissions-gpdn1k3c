class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        for i in range(n):
            while 1 <= nums[i] <= n and nums[i] != nums[nums[i] - 1]:
                correct_index = nums[i] - 1
                nums[i], nums[correct_index] = nums[correct_index], nums[i]
        # nums = [100, 200, 3, -2, 4, 1]
        # nums becomes = [1, 200, 3, -2, 4, 100]

        for i in range(n):
            if nums[i] != 1 + i:
                return 1 + i
            
        return n + 1