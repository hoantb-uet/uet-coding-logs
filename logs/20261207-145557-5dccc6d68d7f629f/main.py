n=list(map(int,input().split()))
k=[]
for i in n:
  i+=i
  k.append(i)
print(k)