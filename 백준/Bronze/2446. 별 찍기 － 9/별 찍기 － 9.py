import sys
input = sys.stdin.readline




n=int(input())

for i in range(n,1,-1):
    l=" "*(n-i)
    
    m="*"* (2*i-1)
    print(l+m)

for i in range(1,n+1):
    l=" "*(n-i)
    
    m="*"* (2*i-1)
    print(l+m)