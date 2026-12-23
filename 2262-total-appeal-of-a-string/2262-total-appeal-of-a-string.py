class Solution:
    def appealSum(self, s: str) -> int:
        last_seen = {}
        total_appeal = 0
        current_appeal = 0
        
        for i, char in enumerate(s):
            # If char was seen before, it only adds new appeal to substrings 
            # starting after its last seen index.
            prev_index = last_seen.get(char, -1)
            current_appeal += (i - prev_index)
            
            total_appeal += current_appeal
            last_seen[char] = i
            
        return total_appeal