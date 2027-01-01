class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows=len(grid)
        cols=len(grid[0])
        count=0
        def dfs(r,c):
            stack=[(r,c)]
            while stack:
                x,y=stack.pop()
                if x<0 or x>=rows or y<0 or y>=cols:
                    continue
                if grid[x][y]=="0":
                    continue
                grid[x][y]="0"
                stack.append((x+1,y))
                stack.append((x-1,y))
                stack.append((x,y-1))
                stack.append((x,y+1))
        for i in range(rows):
            for j in range(cols):
                if grid[i][j]=="1":
                    count+=1
                    dfs(i,j)
        return count
