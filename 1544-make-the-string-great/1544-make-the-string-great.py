class Solution:
    def makeGood(self, s: str) -> str:
        stack = []
        
        for char in s:
            # Check if the stack has elements and if the top of the stack 
            # forms a bad pair with the current character (different case, same letter)
            if stack and abs(ord(stack[-1]) - ord(char)) == 32:
                stack.pop()  # Remove the bad pair match
            else:
                stack.append(char)  # Keep the character
                
        return "".join(stack)
        