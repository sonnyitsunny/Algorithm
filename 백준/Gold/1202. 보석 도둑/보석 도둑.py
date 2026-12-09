

import sys
input = sys.stdin.readline
import heapq

j=[]
bags=[]

N,K=map(int,input().split())
for _ in range(N):
    m,v=map(int,input().split())
    j.append((m,v))


for _ in range(K):
    bags.append(int(input()))

total=0
pq=[]
idx=0
bags.sort()
j.sort()

for bag in bags:

    while idx<N and j[idx][0]<=bag:
        heapq.heappush(pq,-j[idx][1])

        idx+=1

    
    if pq:
        total+=-heapq.heappop(pq)
print(total)