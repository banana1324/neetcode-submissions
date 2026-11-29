from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        good = 0
        bad = deque([])
        time = 0

        for x in range(len(grid)):
            for y in range(len(grid[0])):
                if grid[x][y] == 1:
                    good += 1
                elif grid[x][y] == 2:
                    bad.append([x,y])
        
        if good == 0:
            return 0
        
        while good >0 and bad:
            for i in range(len(bad)):
                curr = bad.popleft()
                y = curr[0]
                x = curr[1]
                
                if y > 0 and grid[y - 1][x] == 1:
                    grid[y-1][x] = 2
                    bad.append([y-1,x])
                    good -=1 
                    

                if x > 0 and grid[y][x - 1] == 1:
                    grid[y][x - 1] = 2
                    bad.append([y, x -1])
                    good -=1 
                    
                
                if y < len(grid) -1 and grid[y + 1][x] == 1:
                    grid[y + 1][x] = 2
                    bad.append([y + 1,x])
                    good -=1 
                    
                
                if x < len(grid[0]) -1 and grid[y][x + 1] == 1:
                    grid[y][x + 1] = 2
                    bad.append([y,x+1])
                    good -=1 

            time += 1
                
        
        if good > 0:
            return -1
        else:
            return time

            

