class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        bucket = {
            ')' : '(',
            '}' : '{',
            ']' : '['
        }
        for i in s: 
            if i in bucket:
                if stack and stack[-1] == bucket[i]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
        return True if not stack else False

        
