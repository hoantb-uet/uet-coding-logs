n=tuple(map(int,input().split()))
k=int(input())
k=k%len(n)
a=n[k:]+n[:k]
print(a)