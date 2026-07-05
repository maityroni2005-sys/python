# f=open('myfile.txt','r')
# text=f.read()
# print(text)
# f.close()
# f=open('myfile.txt','a')
# f.write('how are you?')
# f.close()
# with open('myfile.txt','a') as f:
#     f.write('you are welcome in my file!')


with open('myfile.txt','r') as f:
    f.seek(10)   ##move to the 10th byte in the file
    data = f.read(5)  ##read the next 5 bytes
    print(data)

with open('sample.txt','w') as f:
    f.write("Hello World")
    f.truncate(7)

with open('sample.txt','r') as f:
    print(f.read())

