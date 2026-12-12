import sys
input = sys.stdin.readline


#print(ord("Z")-55) - 35

arr=input().split()

num=arr[0][::-1]
t=int(arr[1])

result=0

for i in range(len(num)):
    a=num[i]
    if a.isalpha():
        result+=(ord(a)-55)*(t**i)
    else:
        a=int(a)
        result+=a*(t**i)
print(result)