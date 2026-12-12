import sys
input = sys.stdin.readline
from collections import deque

N,M=map(int,input().split())

graph=[]

for _ in range(N):
    graph.append(list(map(int,input().split())))

visited=[[0]*M for _ in range(N)]


cnt=0

dx=[-1,1,0,0]
dy=[0,0,-1,1]


def bfs(x,y):
   
    visited[x][y]=cnt
    q=deque()
    q.append((x,y))

    while q:
        x,y=q.popleft()

        for k in range(4):
            nx=x+dx[k]
            ny=y+dy[k]
            if 0<=nx<N and 0<=ny<M:
                if visited[nx][ny]==0 and graph[nx][ny]==1:
                    visited[nx][ny]=cnt
                    q.append((nx,ny))



for i in range(N):
    for j in range(M):
        if graph[i][j]==1 and visited[i][j]==0:
            cnt+=1
            bfs(i,j)


print(cnt)

ans=[0]*(cnt+1)
for i in range(N):
    for j in range(M):
        if visited[i][j]!=0:
            ans[visited[i][j]]+=1

print(max(ans))