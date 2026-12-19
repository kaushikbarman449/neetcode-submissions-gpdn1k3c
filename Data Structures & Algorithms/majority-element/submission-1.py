class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = 0
        majorityElement = None

        for num in nums:
            if count == 0:
                count = 1
                majorityElement = num
            elif num == majorityElement:
                count += 1
            else:
                count -= 1
        
        majorityElementCount = 0
        for num in nums:
            if num == majorityElement:
                majorityElementCount += 1
        
        if majorityElementCount > len(nums) // 2:
            return majorityElement
        
        return -1