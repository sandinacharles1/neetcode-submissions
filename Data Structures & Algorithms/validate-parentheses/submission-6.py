class Solution:
    def isValid(self, s: str) -> bool:
        matching_parentheses = {
            "(":")",
            "{":"}",
            "[":"]"
        }
        opening_parentheses = []

        for parenthesis in s:
            if parenthesis in matching_parentheses:
                opening_parentheses.append(parenthesis)
            else:
                if not opening_parentheses:
                    return False
                corresponding_parenthesis = matching_parentheses[opening_parentheses.pop()]
                if parenthesis != corresponding_parenthesis:
                    return False
        
        return True if not opening_parentheses else False
            