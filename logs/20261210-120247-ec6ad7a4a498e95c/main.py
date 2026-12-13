n=list(map(int,input().split()))
k=int(input())
for x,y in n:
  if x+y==k:
    s=(x, y)
print(s)