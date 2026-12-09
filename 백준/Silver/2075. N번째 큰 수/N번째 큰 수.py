

import sys
input = sys.stdin.readline
import heapq

N=int(input())

heap=[]
for _ in range(N):

    nums=list(map(int,input().split()))

    for num in nums:

        heapq.heappush(heap,num)

        if N<len(heap):
            heapq.heappop(heap)

print(heapq.heappop(heap))
        