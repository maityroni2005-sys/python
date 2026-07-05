# def gmean(a,b):
#     gmean=(a*b)/(a+b)
#     print(gmean)

# a=9
# b=6
# gmean(a,b)
# c=300
# d=89
# gmean(c,d)

# def isgreater(a,b):
#     if(a>b):
#         print("The number is greater")
#     else:
#         print("The number is not greater")
# a=78
# b=9
# isgreater(a,b)
# def islesser(a,b):
#     if(a<b):
#         print("The number is lesser")
#     else:
#         print("The number is not lesser")
# a=78
# b=98
# islesser(a,b)
# def name(fname,lname):
#     print("Hello",fname,lname)
# name("Roni","Adish")

# def average(*numbers):
#     sum=0
#     for i in numbers:
#         sum=sum+i
#     print(sum/len(numbers))
# average(5,9,8)

###enumerate function
# place=["italy","rome","paris","uk","wb","karnatak"]
# for index,place in  enumerate(place):
#     print(place)
#     if(index==4):
#         print("WOW")

# place=["italy","rome","paris","uk","wb","karnatak"]
# for index,place in  enumerate(place,start=1):
#     print(place)
#     if(index==4):
#         print("WOW")

# def appl(fx,value):
#     return 7+ fx(value)

# cube = lambda x:x*x*x
# print(cube(5))
# print(appl(lambda x:x*x*x,2))

# def cube(x):
#     return x*x*x

# print(cube(2))

# l=[1,6,9,4,8]
# newl=[]
# for item in l:
#     newl.append(cube(item))
# print(newl)

# ##map function
# newl=list(map(cube,l)) # if we use lamda x:x*x*x insteaded of cube it can also run..
# print(newl)
# ##filter function
# def filter_function(a):
#     return a>3
# newwl=list(filter(filter_function,l))
# print(newwl)
##filter function
from functools import reduce
num=[1,7,3,5,9]
new_sum=(reduce(lambda x,y:x*y,num))
print(new_sum)