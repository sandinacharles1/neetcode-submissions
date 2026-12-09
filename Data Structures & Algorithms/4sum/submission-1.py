class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        nums_length = len(nums)
        output = []

        for index1 in range(nums_length):
            if (index1 > 0) and (nums[index1] == nums[index1 - 1]): continue
            
            for index2 in range(index1 + 1, nums_length):
                if (index2 > index1 + 1) and (nums[index2] == nums[index2 - 1]): continue

                index3, index4 = index2 + 1, nums_length - 1
                nums1, nums2 = nums[index1], nums[index2]
                amount_needed = target - (nums1 + nums2)
                
                while index3 < index4:
                    nums3, nums4 = nums[index3], nums[index4]
                    subtotal = nums3 + nums4

                    if subtotal < amount_needed:
                        index3 += 1 
                    elif subtotal > amount_needed:
                        index4 -= 1
                    else:
                        output.append([nums1, nums2, nums3, nums4])
                        index3 += 1
                        index4 -= 1
                        
                        while (index2 + 1 < index3 < nums_length) and (nums[index3] == nums[index3 - 1]):  index3 += 1
                        while (index4 < nums_length - 2) and (nums[index4] == nums[index4 + 1]): index4 -= 1
        return output