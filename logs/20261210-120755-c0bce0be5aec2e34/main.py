n=list(map(int,input().split()))
k=int(input())
s=()
for x,y in enumerate(n):
  if x+y==k:
    s.append(x,y)
print(s)