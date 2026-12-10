import sys
input = sys.stdin.readline

n=int(input())
s,e=map(int,input().split())
m=int(input())

visited=[False]*(n+1)
graph=[[] for _ in range(n+1)]

for _ in range(m):
    u,v=map(int,input().split())
    graph[u].append(v)
    graph[v].append(u)


answer=[]

def dfs(now,x):
    
    visited[now]=True

    if now == e:
        answer.append(x)
        return

    for nxt in graph[now]:
        if not visited[nxt]:
            
            dfs(nxt,x+1)



dfs(s,0)
if visited[s] and visited[e]:
    print(answer[0])
else:
    print(-1)