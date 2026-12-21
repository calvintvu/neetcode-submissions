class Solution:
    def isValid(self, s: str) -> bool:
        close_to_open = {
            ')':'(',
            ']':'[',
            '}':'{'
        }
        closing = set([')', '}', ']'])
        opening = set(['(', '{', '['])
        stack = []
        for i in range(len(s)):
            if stack and s[i] in closing:
                if close_to_open[s[i]] != stack[-1]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(s[i])
        print(stack)
        return len(stack) == 0
