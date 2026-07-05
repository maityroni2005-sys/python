# for i in range(11):
#     print(i)

# for i in range(0,21,2):
#     print(i)

# i=0
# n=int(input("Enter a number:"))
# while(i<=10):
#     print(n,"x",i,"=",(n*i))
#     i=i+1

# n=int(input("Enter a number:"))
# x=0
# for i in range(1,n+1):
#     x = x+i
# print(x)

# count=0
# n=int(input("Enter a number:"))
# while(n!=0):
#     n=n//10
#     count=count+1
# print(count)

# rev=0
# n=int(input("Enter a number:"))
# while(n!=0):
#     a=(n%10)
#     rev=rev*10+a
#     n=n//10
# print(rev)

# sum=0
# n=int(input("Enter a number:"))
# while(n!=0):
#     a=(n%10)
#     sum=sum+a
#     n=n//10
# print(sum)

# a=1
# n=int(input("Enter a number:"))
# while(n!=0):
#     a=a*n
#     n=n-1
# print(a)

# n=int(input("Enter a number:"))
# a=1
# for i in range(1,n+1):  ##same question byt in for loop
#     a*=i
# print(a)

# n=int(input("Enter a number:"))
# rev=0
# b=n
# while(n!=0):
#     a=(n%10)
#     rev=rev*10+a
#     n=n//10
# if(b==rev):
#     print("Paindrome number")
# else:
#     print("Not a palindrom number")

# def greet(name):
#     print("Hello",name,"welcome to python")
# greet("rahul")

# def total_num(numbers):
#     total=0
#     for i in numbers:
#         total=total+i
#     return(total)

# p=total_num([1,2,3,4,5,6,58,98,65])
# print(p)

# def total_num(numbers):
#     total=1
#     for i in numbers:
#         total=total*i
#     return(total)

# p=total_num([1,2,3,90,98,3,45])
# print(p)

# def large_num(numbers):
#     numbers.sort()
#     return(numbers[len(numbers)-1])

# p=large_num([9,65,-8,2,4])
# print(p)
# b=large_num([-3,-2,-1,0,5])
# print(b)


# p=[]
# i=(input("Take a number:"))
# for numbers in i:
#     p.append(numbers)
# print(large_num(p))
# print(p)
    
# def smaller_num(numbers):
#     numbers.sort()
#     return(numbers[0])

# p=smaller_num([9,65,-8,2,4])
# print(p)
# b=smaller_num([2,6,9,-6,3])
# print(b)

# t=0
# sample_list =["abc", "xyz", "aba","1221"]
# for word in sample_list:
#     if(word[0] == word[len(word)-1]):
#         t += 1
# print(t)

# p=() 
# t=((2, 5), (1, 2), (4, 4), (2, 3), (2, 1))
# t.sort()

word=input("Take a word:")
user=input("code OR decode:")
if user=="code":
    new_word = word[1:] + word[0]
    new_word1 = "xyz"+new_word+"jvh"
    print(new_word1)
if user=="decode":
    trimmed=word[3:-3]
    word=trimmed[-1:]+trimmed[:-1]
    print(word)
