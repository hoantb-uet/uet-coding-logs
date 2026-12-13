n=input().split()
k=input()
a=1
if k not in n:
  print(-1)
else:
  for i in n:
    if k!=i:
      a+=1
    if k==i:
        break
  print(a)