class Solution:
    def isPalindrome(self, s: str) -> bool:
        start_idx, end_idx = 0, len(s) - 1
        
        while start_idx <= end_idx:
            if not s[start_idx].isalnum():
                start_idx += 1
            elif not s[end_idx].isalnum():
                end_idx -= 1
            else:
                if s[start_idx].lower() != s[end_idx].lower():
                    return False

                start_idx += 1
                end_idx -= 1
        return True