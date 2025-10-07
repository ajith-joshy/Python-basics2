#write a program to find a word in a file
s='python'
f=open('p.txt','r')
if s in f.read():
    print("Found")
else:
    print("not found")
print()

#write a program to print the last 5 lines from a file
f=open('l.txt','r')
m=f.readlines()
print(m[-1:-6:-1])  #list type answer
print()
#OR
f=open('l.txt','r')
for i in range(-5,0):
    print(m[i]) #string type answer
print()

#write a program to find the number of letters,digits and spaces inside the file
f=open('l.txt','r')
s=f.read()
count_l=0
count_d=0
count_s=0
for i in s:
    if i.isalpha():
        count_l+=1
    elif i.isdigit():
        count_d+=1
    elif i.isspace():
        count_s+=1
    else:
        pass
print("Count of letters:",count_l)
print("Count of digits:",count_d)
print("Count of spaces:",count_s)
print()

#write a program to change the second line inside the file
f=open('l.txt','r')
s=f.readlines()
s[1]='line2 is changed\n'   #updating second line in list
print(s)

f=open('l.txt','w')
f.writelines(s) #writes into textfile using writelines

