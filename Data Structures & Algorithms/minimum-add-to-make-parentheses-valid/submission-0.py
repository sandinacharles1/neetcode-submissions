class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        opening_parentheses = 0
        closing_parentheses = 0
        min_add = 0
        for parenthesis in s:
            if parenthesis == "(": opening_parentheses += 1
            else: 
                closing_parentheses += 1
                if closing_parentheses > opening_parentheses:
                    min_add += 1
                    opening_parentheses += 1 
        
        if closing_parentheses < opening_parentheses:
            min_add += opening_parentheses - closing_parentheses
        return min_add