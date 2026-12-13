n=list(map(int,input().split()))
k=[]
for i in n:
  for j in range(i):
    i+=j
    k.append(i)
print(k)