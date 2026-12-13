def hamming_distance(x, y):
  distance=1 + abs(len(x)
  if x==y:
    return 0
  else:
    distance=1 + abs(len(x)-len(y))
    while x>0 and y>0:
      if (x%2)!=(y%2):
        distance+=1
    
      x//=2
      y//=2
    return distance
x, y = map(int, input().split())
print(hamming_distance(x, y))