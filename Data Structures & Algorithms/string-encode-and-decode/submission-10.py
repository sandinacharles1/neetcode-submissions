class Solution:

    def encode(self, strs: List[str]) -> str:
        for index, string in enumerate(strs):
            strs[index] = str(len(string)) + "#" + string
        return "".join(strs)
    
    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        
        num_start_idx = 0
        num_end_idx = 0
        
        while num_start_idx < len(s):
            
            while s[num_end_idx] != "#": #The index we get will be the #
                num_end_idx += 1
            
            number_size = int(s[num_start_idx:num_end_idx])
            final_letter = num_end_idx + number_size + 1

            decoded_strs.append(s[num_end_idx + 1: final_letter])
            
            num_start_idx = final_letter
            num_end_idx = final_letter
        
        return decoded_strs
