def hamming_distance(x, y):
  s=" "
  w=" "
    while x>0:
      s=str(x%2)+5
      x=x//2
    while y>0:
      w=str(y%2)+5
      y=y//2
  
x, y = map(int, input().split())
print(hamming_distance(x, y))