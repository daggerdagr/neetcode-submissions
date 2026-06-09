class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        given a grid,
            explore every space until you find an island
                explore that found island completely - use stack or deck, it doesn't matter
                    when we're on a space (including starting space),
                        add nearby spaces to explore next
                        mark current space as visited so we can skip it when we see it again
                increase island count by 1
        
        return final island count
        """
        islandCt = 0
        visited = set()
        gridHeight = len(grid)
        gridLength = len(grid[0])

        def exploreIsland(startIRow, startICol):
            spacesToExplore = [(startIRow, startICol)]

            while spacesToExplore:
                iRow, iCol = spacesToExplore.pop()
                if not (0 <= iRow < gridHeight) or not (0 <= iCol < gridLength):
                    continue
                if grid[iRow][iCol] == "1" and (iRow, iCol) not in visited:
                    visited.add((iRow, iCol))
                    spacesToExplore.extend([(iRow - 1, iCol), (iRow + 1, iCol), (iRow, iCol - 1), (iRow, iCol + 1)])

        for iR, row in enumerate(grid):
            for iC, space in enumerate(row):
                if space == "1":
                    if (iR, iC) in visited:
                        continue
                    else:
                        exploreIsland(iR, iC)
                        islandCt += 1
        
        return islandCt
                    
