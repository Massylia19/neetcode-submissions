class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        correspondingBrackets = {
            "(" : ")",
            "[" : "]",
            "{" : "}"
        }

        for br in s: 
            if br in correspondingBrackets:
                stack.append(br)
                continue

            if not stack or br != correspondingBrackets[stack[-1]]: 
                return False

            stack.pop()
        
        return len(stack) == 0

        



          