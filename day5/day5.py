'''
Numeric datatypes ---> int,float,complex
boolean ---> True/Flash


#boolean ---> validation and checking cases
password= True
print(type(password))

#Convert the above case ---> other types --->int,float,complex
a=int(password)
print(a)
print(type(a))

#int,float,bool,complex,can perform arithemetic operation
print(2+3,5+True-35+2+5j)


#sequence Types ---> Lists,Strings,Triples,Sets,FrozenSets,Mapping (Dict)

#Sequence is a Collections of object (same/different)

#Lists ---> A List is a Mutabale,Oreded,Index,Heterogenous Sequence type
#We Will enclose it in square brackets,we sep by commas
subjects = ['pytho',2.5,'mysql',4.5,'html','css']
print(subjects)
print(type(subjects))
print(len(subjects))
print(subjects[0])
#Mutable ---> we can modify the elements in the collections
subjects[1] = "Fastap"
print(subjects)

#Typecasting for above lists --->int,float,complex,bool
a = bool(subjects)
print(a)
b = float(4.5)
print(b)

#Stgring ---> sequence of unicode characters,where we use single,double
#string are index,ordered,immutable sequence
name = 'Codegnan'
place = 'Vizag'
print(name)
print(type(name))
print(len(name))
print(name[3])


a= '1234'
print(a)
print(type(a))


c='12.55'
d=float(c)
print(d)
print(type(c))
'''

#Tuples --->it is an indexed,ordered,immutable sequence,we use parenthesis
#to dentoe the data,,(coordinates,directions)
data = (1,2,3,4,'codegnan')

print(data)
print(type(data))
print(len(data))
print(data[1])







