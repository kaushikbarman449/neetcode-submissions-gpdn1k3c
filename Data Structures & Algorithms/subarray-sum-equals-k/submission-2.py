class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = 0
        prefixMap = {0 : 1}
        count = 0

        for num in nums:
            prefix += num
            diff = prefix - k

            if diff in prefixMap:
                count += prefixMap[diff]

            if prefix in prefixMap:
                prefixMap[prefix] += 1
            else:
                prefixMap[prefix] = 1
        
        return count