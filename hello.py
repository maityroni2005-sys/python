# print("hello world")
# print("hello world,7")
# print(78/28)


#print("jonny jonny,yes papa \n eating sugar,no papa \n telling lies,no papa \n open your mouth, ha ha haaa ");

# print("hello") #print(hello world)  

# '''print("hello")'''

# print("jonny jonny\"yes papa\"eating sugar\"no papa\"")

# print("hii",97,2.55,sep="-")

##exception handeling

# a=(input("Take a number:"))
# print(f"Multiplication table of {a} is -")
# try:
#     for i in range(1,11):
#         print(f"{int(a)} X {i} = {int(a) * i}")
# except ValueError:
#     print("It is not an integer")

##finally keyword

# def fun1():
#     try:
#         l=[2,8,6,4,9,3]
#         x=int(input("Enter the index:"))
#         print(l[x])
#         return 1
#     except:
#         print("error occured")
#         return 0

#     finally:
#         print("I am always executed")
# x = fun1()
# print(x)

##custom error
# a=(input("Enter a number between 1 to 10 (or type quit):"))
# if a == "quit":
#     print("No error")
# else:
#     try:
#         a=int(a)
#         if a>0 and a<10: 
#             print("The entering value is :",a)
#     except:
#         print("Error occured")
    
name="roni"
print(name)
def welcome():
    print("Welcome to 100 days of code with harry")

welcome()