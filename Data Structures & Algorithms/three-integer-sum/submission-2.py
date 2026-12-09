class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        nums_length = len(nums)
        output = []
        
        for index1 in range(nums_length):
            if (index1 > 0) and (nums[index1] == nums[index1 - 1]):
                continue 
            
            nums1 = nums[index1]
            index2, index3 = index1 + 1, nums_length - 1
            
            while index2 < index3:
                nums2, nums3 = nums[index2], nums[index3]
                sum = nums1 + nums2 + nums3

                if sum > 0: index3 -= 1
                elif sum < 0: index2 += 1
                else:
                    output.append([nums1,nums2,nums3])
                    while index2 < len(nums) and nums[index2] == nums2: index2 += 1
                    while index3 >= 0 and nums[index3] == nums3: index3 -= 1
        return output