n=list(map(int,input().split()))
k=[]
tong=0
for i in n:
  tong+=i
  k.append(tong)
print(k)