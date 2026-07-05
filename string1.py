# print("He said,\"I want to eat an apple\".")
# ok=("He said,\"I want to eat an apple\".")

# hello="""hello harmyne
# my name is roni
# how are you?
# i am fine
# where are you studing"""
# print(hello)
# for character in hello:
#     print(character)
# print(len(hello))
# print(len(ok))
# print(ok[0:-15])
# name="&&&harry&&&&&&"
# print(name[-4:-2])
# print(name.upper())
# print(name.lower())
# print(name.rstrip("&"))
# print(name.replace("&&&harry&&&&&&","john"))
# talk="Hey,my name is roni maity and i am a 3rd year b.tech student"
# print(talk.find("3rd"))
# talk="Hey,my name is roni maity and i am a 3rd year b.tech student"
# print(talk.isalnum())
# print(talk.isalpha())
# print(talk.islower())
# print(talk.isprintable())
# print(talk.isspace())   ##if it is contain only space by space or tab
# print(talk.istitle())   ##if every letters of the sentence start by capital word
# print(talk.swapcase())
# print(talk.title())

##f-string

# r="My name is {} and my country is {}"
# name="Roni"
# country="INDIA"
# # print(r.format(name,country))
# print(f"My name is {name} and my country is {country}")
# print(f"My name is {{name}} and my country is {{country}}")
# price=56.6465468
# p=f"For price only {price:.2f}"
# print(p)

##doc-string

# def square(n):
#     '''take a number as n and print the square of n'''
#     print(n**3)
# square(77)
# print(__doc__)
# print(square.__doc__)

##recursion

# def factorial(n):
#     if(n==0 or n==1):
#         return 1
#     else:
#         return n * factorial (n-1)

# print(factorial(5))

def fibonacci(n):
    if n==0 :
        return 0
    elif n==1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(10))