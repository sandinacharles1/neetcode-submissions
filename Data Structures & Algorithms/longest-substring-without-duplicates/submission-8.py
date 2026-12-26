class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_in_window = set()
        longest_substring = 0
        start_idx, end_idx = 0, 0

        for end_idx in range(len(s)):
            end_char = s[end_idx]
            
            while end_char in char_in_window:
                char_in_window.remove(s[start_idx])
                start_idx += 1
            
            char_in_window.add(end_char)
            longest_substring = max(longest_substring , (end_idx - start_idx + 1))
        return longest_substring