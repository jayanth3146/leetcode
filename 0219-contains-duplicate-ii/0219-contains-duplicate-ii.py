class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        seen_indices = {}
        
        for index, num in enumerate(nums):
            # Check if the number was seen before and if it's within the k-distance
            if num in seen_indices and index - seen_indices[num] <= k:
                return True
            
            # Always update the map with the latest index for this number
            seen_indices[num] = index
            
        return False
        