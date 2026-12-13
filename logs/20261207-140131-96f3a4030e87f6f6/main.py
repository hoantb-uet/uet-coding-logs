def is_isomorphic(a, b):
  ab={}
  ba={}
  for x,y in zip(a,b):
    if x in ab and ab[x]!=y:
      return False
    if y in ba and ba[y]!=x:
      return False
    ab[x]=y
    ba[y]=x
  return True
a, b = input().split()
print(is_isomorphic(a, b))