class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        close_to_open = {")": "(", "]": "[", "}": "{"}

        for c in s:
            if c in close_to_open:
                # Check if stack has an element and the top matches
                if stack and stack[-1] == close_to_open[c]:
                    stack.pop()
                else:
                    return False
            else:
                # It's an opening bracket
                stack.append(c)

        # Valid only if no unclosed brackets remain
        return len(stack) == 0
