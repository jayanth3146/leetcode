class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        rows, cols = len(land), len(land[0])
        result = []
        
        for r in range(rows):
            for c in range(cols):
                # Found the top-left corner of a new farmland rectangle
                if land[r][c] == 1:
                    r2, c2 = r, c
                    
                    # Expand downwards to find the bottom boundary
                    while r2 + 1 < rows and land[r2 + 1][c] == 1:
                        r2 += 1
                    
                    # Expand rightwards to find the right boundary
                    while c2 + 1 < cols and land[r][c2 + 1] == 1:
                        c2 += 1
                    
                    # Mark the entire rectangle as visited (0)
                    for i in range(r, r2 + 1):
                        for j in range(c, c2 + 1):
                            land[i][j] = 0
                            
                    result.append([r, c, r2, c2])
                    
        return result