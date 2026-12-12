import sys
input = sys.stdin.readline
from collections import deque



def dfs(now):
    global cnt
    visited[now]=True


    for nxt in graph[now]:
        if not visited[nxt]:
            cnt+=1
            dfs(nxt)


T=int(input())
for _ in range(T):
    N,M=map(int,input().split())
    graph=[[]for _ in range(N+1)]

    visited=[False]*(N+1)
    for _ in range(M):
        a,b=map(int,input().split())
        graph[a].append(b)
        graph[b].append(a)


    cnt=0

    

    dfs(1)
    print(cnt)
