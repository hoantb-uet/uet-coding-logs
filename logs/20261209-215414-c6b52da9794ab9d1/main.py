a=eval(input())
b=eval(input())
k={}
for x,y in a.items():
  if x in k:
    k[x]+=y
  else:
    k[x]=y
print(k)