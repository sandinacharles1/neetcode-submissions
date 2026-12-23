from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequent_elements = []
        
        num_to_frequency = Counter(nums)
        frequency_to_num = [[] for i in range(len(nums) + 1)]

        for num, frequency in num_to_frequency.items():
            frequency_to_num[frequency].append(num)
        
        index = -1
        while len(frequent_elements) < k:
            for num in frequency_to_num[index]:
                frequent_elements.append(num)
               
                if len(frequent_elements) == k:
                    break
                
            index -= 1
        return frequent_elements
        
