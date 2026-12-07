class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        buckets = 0
        i = 0
        n = len(hamsters)
        
        while i < n:
            if hamsters[i] == 'H':
                # Case 1: The hamster is already fed by a bucket placed on its left
                # (This happens if we placed a bucket at i - 1 during a previous step)
                # We don't need to do anything since it's already covered.
                
                # Case 2: Try to place a bucket on the right (i + 1) to maximize sharing
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    # Skip the next two positions (i + 1 is the bucket, i + 2 is potentially 
                    # another hamster that is now safely fed by this bucket)
                    i += 3 
                    continue
                
                # Case 3: Right is blocked or out of bounds. Try to place a bucket on the left (i - 1)
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                    # No need to skip extra spaces since this bucket only helps the current hamster
                
                # Case 4: Neither left nor right is an empty space. It's impossible to feed this hamster.
                else:
                    return -1
            
            i += 1
            
        return buckets