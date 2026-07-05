# types of data(int,float,string,none)

# a=2.7834
# print(a)
# c="hello"
# b=34-89
# print(b)
# b1=34+89
# print(b1)
# b2=34*89
# print(b2)
# print(b1+b2)
# print(type(b1+b2))
# print(type(a))
# print(type(c))

# types of data(list,tuple)

# a=[11,67,'roni',6.903,"apple",None,False]
# print(type(a))
# b=(67,"harry",7.095,True)
# print(type(b))

##local && global variable

x=20 #Global variable

def numbers():
    global x  #Now it is global variable
    x=8
    y=7 #local variable
    print(y)

numbers()
print(x)
