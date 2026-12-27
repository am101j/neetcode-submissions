class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {'}': '{',')': '(',']': '['}

        stack = []
        for b in s:
            if b not in pairs:
                stack.append(b)
            else:
                if not stack or stack[-1] != pairs[b]:
                    return False
                else:
                    stack.pop()
        
        if not stack:
            return True
        else:
            return False
