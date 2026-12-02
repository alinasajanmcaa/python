a=int(input("enter first no:"))
b=int(input("enter second no:"))
for i in range(1,min(a,b)+1):
  if a%1==0 and b%1==0:
    gcd=i
print(gcd)
