class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        
        for char in s:
            # Check if the stack is non-empty and the top character is consecutive
            # A difference of 1 handles normal adjacent letters (e.g., 'a' and 'b')
            # A difference of 25 handles circular wrap-around ('a' and 'z')
            if stack and abs(ord(stack[-1]) - ord(char)) in (1, 25):
                stack.pop()
            else:
                stack.append(char)
                
        return "".join(stack)
