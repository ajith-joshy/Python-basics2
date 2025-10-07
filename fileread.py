#to read a file
# f=open('k.txt','r') #opens the file in read mode if the file exists in directory
                    #and returns its ref to f else shows error
# s=f.read()
# print(s)

# s=f.read(5)
# print(s)

# s=f.readlines()
# print(s)

# s=f.readline()
# print(s)

#write a program to find the number of lines in a file
f=open('k.txt','r')
s=f.readlines()
print(len(s))

#write a program to find the number of lines in a file
f=open('k.txt','r')
s=f.read()
l=s.split()
print(len(l))
