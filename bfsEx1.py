#to find the fresh fruits and rotten it
from collections import deque

n,m=map(int,input().split())
grid=[list(map(int,input().split())) for _ in range(n)]

fresh=0
queue=deque()
time=0
for i in range(n):
    for j in range(m):
        if grid[i][j]==2:
            queue.append((i,j))
        elif grid[i][j]==1:
            fresh+=1

directions=(1,0),(-1,0),(0,1),(0,-1)
while queue and fresh>0:
    size=len(queue)
    for i in range(size):
        r,c=queue.popleft()
        for dr ,dc in directions:
           nr,nc=r+dr,dc+c
           if 0<=nr<n and 0<=nc<m and grid[nr][nc]==1:
              grid[nr][nc]=2
              fresh-=1
              queue.append((nr,nc))
    time+=1
if fresh==0:
    print(time)
else:
    print(-1)

