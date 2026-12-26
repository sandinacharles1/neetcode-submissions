class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_to_idx = {nums[i] : i for i in range(len(nums))}
        
        for index, num in enumerate(nums):
            complement = target - num
            
            if target - num in num_to_idx and index != num_to_idx[complement]:
                return [index, num_to_idx[complement]]

