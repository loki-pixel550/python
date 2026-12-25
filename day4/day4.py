# Float into int,bool,complex
a=10.0
print(int(a))
print(bool(a))
print(complex(a))

#Bool into int,float,complex
b=True
print(int(b))
print(float(b))
print(complex(b))

#complex into int,bool,float
c=10+5j
print(int(c.real))
print(bool(c))
print (float(c.real))

