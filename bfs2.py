#2.BFS-GRID based cells

from collections import deque
n, m = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]
def bfs(strow,stcol):
    visited = set()
    queue = deque()
    queue.append((strow,stcol))
    visited.add((strow,stcol))
    while queue:
        r,c=queue.popleft()
        print(((r,c)),end=' ')
        dir=(0,1),(0,-1),(1,0),(-1,0)
        for dr,dc in dir:
            nr,nc=r+dr,c+dc
            if ( 0<=nr<n and 0<=nc<m and grid[nr][nc]==1 and (nr,nc) not in visited ):
                queue.append((nr,nc))
                visited.add((nr,nc))

bfs(0,0)




