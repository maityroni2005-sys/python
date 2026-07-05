# p=(65,9,3,9,6,30,7,3,1,3)
# t=p.index(3,4,9)
# print(t)
# print(type(p))

##KBC
score=0
question=["what is my name?\n(1)is roni\n(2)is soni\n(3)is toni\n(4)is poni\n",
"which planet is known as the red?\n(1)is venus\n(2)is mars\n(3)is jupiter\n(4)is saturn\n",
"What is the capital of India?\n(1)is Mumbai\n(2)is Kolkata\n(3)is new delhi\n(4)is chennai",
"How many continents are there in the world?\n(1)is 5\n(2)is 6\n(3)is 7\n(4)is 8","Which is "
"the tallest animal in the world?\n(1)is elephant\n(2)is giraffe\n(3)is camel\n(4)is blue whale" ]
t=[1,2,3,3,3]
for i in range(0,5):
    print(question[i])
    answer=(int(input("Choose an option:")))
    if(answer==t[i]):
        score+=200
    else:
        score-=100
print("Congratulation you won :",score,"rupees")   