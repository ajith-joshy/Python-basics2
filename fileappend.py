# f=open('k.txt','a')
# f.write('python')
# f.close()

#write a program to read a file and append that contents into another text file
# f=open('p.txt','w')
# f.write('Hai, I am Ajith')

#f1=open('p.txt','r')
# content=f1.read()
# f1.close()

# f2=open('k.txt','a')
# f2.write(content)
# f2.close()

# f=open('k.txt','a+')
# f.write('python')
# f.seek(0,0)
# s=f.read()
# print(s)

import os
os.remove('k.txt')