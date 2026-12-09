

import sys
input = sys.stdin.readline
import heapq

N=int(input())
nums=[]
for _ in range(N):

    x=int(input())
    
    if x>0:
        heapq.heappush(nums,(x,x))
    elif x<0:
        heapq.heappush(nums,(-x,x))
    else:
        if nums:
            print(heapq.heappop(nums)[1])
        else:
            print(0)


