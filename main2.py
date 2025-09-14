nr=int(input("enter the numarator:"))
dn=int(input("enter the denominator:"))
ans=nr%dn
if(ans==0):
    print(f"{nr} is divisible by {dn}")
else:
    print(f"{nr} is not divisible by {dn}")