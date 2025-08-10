unit = int(input("enter a unit "))
if unit<50:
    amount = unit*2
    tax=25
elif unit<=100:
    amount = 100+((unit - 50)*3)
    tax=35
elif unit<=200:
    amount = 100+150+((unit - 100)*4)
    tax = 45
else:
    amount = 100+150+400+((unit - 200)*5)
    tax = 50
total = amount+tax
print(total)       