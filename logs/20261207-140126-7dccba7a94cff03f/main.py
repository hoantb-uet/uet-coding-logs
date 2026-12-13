def factorial(n):
  k=1
  for i in range(1,n+1):
    k*=i
  return k
n = int(input())
print(factorial(n))