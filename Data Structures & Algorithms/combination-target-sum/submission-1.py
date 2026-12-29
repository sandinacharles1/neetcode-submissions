class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        curr_sum = 0
        combinations = []
        curr_combination = []
        
        def _backtracking(index):
            nonlocal curr_sum
            if curr_sum > target or index >= len(nums):
                return
            if curr_sum == target:
                combinations.append(curr_combination.copy())
                return
            num = nums[index]

            curr_sum += num
            curr_combination.append(num)
            _backtracking(index)
            curr_sum -= num
            curr_combination.pop()

            _backtracking(index + 1)

        _backtracking(0)
        return combinations