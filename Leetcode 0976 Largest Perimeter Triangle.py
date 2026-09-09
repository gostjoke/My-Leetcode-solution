# 2026/09/09

class Solution:
    def largestPerimeter(self, nums: List[int]) -> int:
        nums = sorted(nums, reverse=True)
        for i in range(2, len(nums)):
            if nums[i-2] < nums[i-1] + nums[i]:
                return nums[i] + nums[i-1] + nums[i-2]
        
        return 0


class Solution2:
    def largestPerimeter(self, nums: List[int]) -> int:
        nums.sort()
        max_p = 0
        for i in range(2, len(nums)):
            if nums[i] < nums[i-1] + nums[i-2]:
                max_p = nums[i] + nums[i-1] + nums[i-2]
        
        return max_p
