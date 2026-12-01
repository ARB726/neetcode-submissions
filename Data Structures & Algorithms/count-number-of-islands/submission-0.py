class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        directions = [[1,0], [-1,0],[0,1],[0,-1]]
        countOfIslands = 0
        rows = len(grid) # length of whole 2d list
        cols = len(grid[0]) # length of one list(1d list) in whole 2d list
       
        
        def bfs(r , c):
            q = deque()
            grid[r][c] = "0" # for initlizing a list to add in queue

            q.append((r,c)) # store as a tuple

            while q:
                row , col = q.popleft()
                for directionRow , directionCol in directions: # to iterate over rows and columns
                    newRow , newCol = directionRow + row , directionCol + col

                    if (newRow < 0 or 
                        newCol < 0 or 
                        newRow >= rows or
                        newCol >= cols or
                        grid[newRow][newCol] == "0"
                        ):
                        continue
                    
                    q.append((newRow , newCol))
                    grid[newRow][newCol] = "0"
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    bfs(r,c)
                    countOfIslands +=1

        return countOfIslands
            

        