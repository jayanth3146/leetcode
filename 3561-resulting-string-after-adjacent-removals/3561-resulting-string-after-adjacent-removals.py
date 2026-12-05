class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        
        for char in s:
            # Check if stack is not empty and the current character 
            # forms a circular alphabet consecutive pair with the top of the stack
            if stack and abs(ord(char) - ord(stack[-1])) in (1, 25):
                stack.pop()  # Remove the adjacent matching pair
            else:
                stack.append(char)  # Add the character to the stack
                
        return "".join(stack)