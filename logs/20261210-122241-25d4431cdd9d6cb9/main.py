n=list(map(int,input().split()))
k=int(input())
s=[]
for i in range(len(n)):
  for j in range(i+1,len(n)):
    if n[i]+n[j]==k:
      a=(n[i], n[j])
      if a not in s:
        s.append(a)
s=s.sorted()
print(s)