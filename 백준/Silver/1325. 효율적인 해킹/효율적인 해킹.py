import sys
input = sys.stdin.readline
from collections import deque

N,M=map(int,input().split())
graph=[[]for _ in range(N+1)]

for _ in range(M):
    A,B=map(int,input().split())
    graph[B].append(A)

def bfs(now):
    q=deque()
    q.append(now)

    visited[now]=True
    while q:
        now=q.popleft()
        for nxt in graph[now]:
            if not visited[nxt]:
                q.append(nxt)
                visited[nxt]=True


    




res=[0]*(N+1)
for i in range(1,N+1):
    visited=[False]*(N+1)
    bfs(i)
    res[i]=sum(visited)
max_v=max(res)
for i in range(N+1):
    if res[i]==max_v:
        print(i,end=' ')
