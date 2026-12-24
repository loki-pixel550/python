'''
name = "Chintu"
age = 20
price = 55.55
validation = True
print(price)
print(type(price)) #retuns the datatype of an object
print(type(validation))

price = 1250
discount = 0.10
tax = 0.05
bill = (price-(price*discount))
final_bill = bill + (bill*tax)
print(final_bill)


#datatypes ===>ArithmeticError Built-in datatypes ===> Numeric datatypes,boolean datatypes
#none type,sequrnce (Collection ===>ArithmeticError dtrings,Listing,Tuples,Sets
#(mapping)
#python by default alows type

age = 32
print(age)
print(type(age))

#flot ===> discount,prices,temp,pressure,humidity,,,,
discount = 0.5
temperature = 33.5
print(discount)
print(type(discount))

i4 =23
data = 2+i4
print(data)

#complex ===> real and imaginary
#so i is not needed we use j

data = 2+3j
print(type(data))
'''
#Typecasting ===> converting one type to another type
#int ===>float,complex,bool
#Every built-in datatype is a built_in function,,,
age = 9
b = float(age)
print(b)
print(type(b))
c = float()
print(c)
d = complex(age) #converting to complex type,,,
print(d)
e = bool(age) #bool (anything ===> True,bool,nothing ===> flase
print(e)
print(type(e))
