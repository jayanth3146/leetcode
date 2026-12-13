class Solution:
    def replaceDigits(self, s: str) -> str:
        chars = list(s)
        
        # Iterate over all odd indices (where the digits are located)
        for i in range(1, len(chars), 2):
            # Shift the preceding lowercase character by the digit value
            chars[i] = chr(ord(chars[i - 1]) + int(chars[i]))
            
        # Join the list back into a single string
        return "".join(chars)