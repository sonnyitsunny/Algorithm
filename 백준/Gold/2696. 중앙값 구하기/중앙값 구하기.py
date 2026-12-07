

import sys
input = sys.stdin.readline
import heapq

T=int(input())

for _ in range(T):

    size=int(input())
    nums=[]

    cnt=size//10
    m=size%10
    if m>0:
        cnt+=1


    for _ in range(cnt):
        nums.extend(list(map(int,input().split())))
        
    tmp=[] # 하나씩 빼서 넣기
    res=[] # 중앙값 모음

    
    for i in range(size):
        tmp.append(nums[i])
        tmp.sort()

        if i%2==0:
            res.append(tmp[i//2])

    cnt=len(res)//10
    m=len(res)%10
    if m>0:
        cnt+=1

    print(len(res))
    for i in range(cnt):
        s=i*10
        print(*res[s:s+10])




