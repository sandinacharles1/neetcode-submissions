from collections import Counter
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        magazine_letter_count = Counter(magazine)
        for char in ransomNote:
            if char not in magazine_letter_count or magazine_letter_count[char] == 0:
                return False
            magazine_letter_count[char] -= 1
        return True
