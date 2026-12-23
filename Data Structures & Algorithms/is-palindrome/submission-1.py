class Solution:
    def isPalindrome(self, s: str) -> bool:
        normalized_string = "".join(char.lower() for char in s if char.isalnum())
        start_idx, end_idx = 0, len(normalized_string) - 1 

        while start_idx <= end_idx:
            if normalized_string[start_idx] != normalized_string[end_idx]:
                return False
            start_idx += 1
            end_idx -= 1
        return True