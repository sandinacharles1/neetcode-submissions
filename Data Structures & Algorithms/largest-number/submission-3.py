class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        nums.sort(key = lambda x: str(x) * 100, reverse=True)
        return "".join(map(str,nums)) if nums[0] != 0 else "0"
        