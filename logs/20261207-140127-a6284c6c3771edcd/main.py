def is_perfect_number(x):
  k=0  
  if x<=1:
    return False
  for i in range(1,x):
      if x%i==0:
        k+=i
  return k==x

x = int(input())
print(is_perfect_number(x))