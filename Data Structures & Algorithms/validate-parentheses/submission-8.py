class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        correspondingBrackets = {
            "(" : ")",
            "[" : "]",
            "{" : "}"
        }

        for br in s: 
            print(stack)
            if br in correspondingBrackets:
                stack.append(br)
            else:
                if not stack: 
                    return False
                if br == correspondingBrackets[stack[-1]]:
                    stack.pop()
                else:
                    return False
        
        if len(stack) == 0:
            return True
        else:
            return False

        



          