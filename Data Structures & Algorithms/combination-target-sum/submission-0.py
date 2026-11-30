class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        output, subset = [], [0, []]

        def backtrack(index):
            if subset[0] == target:
                output.append(subset[1].copy())
                return
            if index == len(nums):
                return
            
            value = nums[index]
            if subset[0] + value <= target:
                subset[1].append(value)
                subset[0] += value
                backtrack(index)
                subset[0] -= value
                subset[1].pop()
            
            backtrack(index + 1)
        
        backtrack(0)
        return output