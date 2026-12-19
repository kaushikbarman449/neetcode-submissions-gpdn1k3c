class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        prefix = 0
        # store remainder : index
        prefixMap = {0 : -1}
        for i in range(len(nums)):
            prefix += nums[i]
            remainder = prefix % k

            if remainder in prefixMap:
                if i - prefixMap[remainder] >= 2:
                    return True
            else:
                prefixMap[remainder] = i
        return False