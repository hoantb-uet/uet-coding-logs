n=input().split()
k={}
for i in n:
  x,y=i.split(':')
  if x not in k:
    k[x]=[]
  k[x].append(y)
print(k)