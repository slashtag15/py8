c1=10
c2=20
c3=30
avr=(c3+c2+c1)/3
print(avr)
if(avr>c1 and avr>c2 and avr>c3):
    print("avrage is grater")
elif(avr>c1 and avr>c2):
    print("avrage is grater than c1 and c2")
elif(avr>c1 and avr>c3):
    print("avrage is grater than c1 and c3")
elif(avr>c1):
     print("avrage is grater than c1")