import sys
input = sys.stdin.readline


#print(ord("Z")-55) - 35

N,B=map(int,input().split())

res=[]
N=int(N)

while N>0:

    a=N%B
    if a>=10:
        res.append(chr(a+55))
    else:
        res.append((a))

    N=N//B

print(''.join(map(str,res[::-1])))