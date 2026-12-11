class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        #[ - 4 * 3 + 2 1 ]
          # + 2 1
          # 1 + 2 
          #post order tree 
        res = 0
        stack = []
        for token in tokens: 
            if token in ["+", "-", "*", "/"]:
                right = stack.pop()
                left = stack.pop()
                if token == "+":
                    res = right + left

                elif token == "-":
                    res = left - right

                elif token == "*":
                    res = right * left

                else: #/
                    res = int(left / right)
                stack.append(res)
            else:
                stack.append(int(token))
        return stack[-1]