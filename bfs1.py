#basic concept and basic of BFS


#1.basic graph(adjacent matrix style)
from collections import deque
n, e = map(int, input().split())

graph = {i: [] for i in range(n)}

for _ in range(e):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)   # remove for directed graph


def bfs(start,end):
    visited=set()#declared an empty set
    queue=deque()# declared an empty queue
    queue.append(start)
    visited.add(start)

    while queue:
        node =queue.popleft()
        print(node ,end=' ')

        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
bfs(0,graph)