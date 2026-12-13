a=eval(input())
b=eval(input())
k=a.copy()
for x,y in b.items():
  if x in k:
    k[x]+=y
  else:
    k[x]=y
print(k)