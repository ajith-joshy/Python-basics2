# def prime():
#     n=int(input("Enter a number:"))
#     if n>1:
#         for i in range(2,n):
#             if n%i==0:
#                 print(n,"is not a prime number")
#                 break
#             else:
#                 print(n,"is a prime number")
#                 break
#     else:
#         print(n,"is not a prime number")
#
# prime()
from sympy import false


# def fibonacci():
#     l=list(map(int,input("Enter the numbers:").split()))
#     for i in range(2,len(l)):
#         if l[i]!=l[i-1]+l[i-2]:
#             print(l,"is not a fibonacci series")
#             return
#
#     print(l,"is a fibonacci series")
#
# fibonacci()

# def factorial(n):
#     if n>=1:
#         fact=1
#         for i in range(1,n+1):
#             fact=fact*i
#         print(fact)
#     else:
#         print("Invalid number")
# factorial(-8)

# def armstrong():
#     n=int(input("enter a number:"))
#     num=str(n)
#     pow=len(num)
#     check=0
#     for i in num:
#         check=check+int(i)**pow
#     if check==n:
#         print(n,"is an Armstrong number")
#     else:
#         print(n,"is not an Armstrong number")
# armstrong()

# def palindrome():
#     n=input("enter:")
#     rev=""
#     for i in n:
#         rev=rev+i
#     if rev[::-1]==n:
#         print("palindrome")
#     else:
#         print("not a palindrome")
# palindrome()

# def sum_of_digits():
#     n=int(input("enter a number:"))
#     num=str(n)
#     sum=0
#     for i in num:
#         sum=sum+int(i)
#     print(sum)
# sum_of_digits()

# def lcm_and_gcd():
#     n1=int(input('enter a number:'))
#     n2=int(input("enter a number:"))
#     for i in range(1,min(n1,n2)+1):
#         if n1%i==0 and n2%i==0:
#             gcd=i
#     print("gcd:",gcd)
#     lcm=n1*n2//gcd
#     print("lcm:",lcm)
# lcm_and_gcd()

# def lcm_and_gcd2():
#     n1 = int(input('enter a number:'))
#     n2 = int(input("enter a number:"))
#     x=n1
#     y=n2
#     while n2!=0:
#         n1,n2=n2,n1%n2
#     print("gcd is",n1)
#     lcm=x*y//n1
#     print("lcm is",lcm)
# lcm_and_gcd2()

# def leap_year(n):
#     if n%400==0 or n%4==0 and n%100!=0:
#         print(n,'is a leap year')
#     else:
#         print(n,"is not a leap year")
# leap_year(2020)

# def reverse():
#     n=input("enter:")
#     rev=n[::-1]
#     print(rev)
# reverse()

# def unique():
#     l1=list(map(int,input("enter:").split()))
#     l2=[]
#     for i in l1:
#         if l1.count(i)==1:
#             l2.append(i)
#     print(l2)
# unique()

# def duplicate():
#     n=int(input("enter a number:"))
#     n1=""
#     num=str(n)
#     for i in num:
#         if num.count(i)>1 and i not in n1:
#             n1=n1+i
#     print(n1)
# duplicate()

# def right2():
#     n=int(input("enter a number:"))
#     n1=""
#     num=str(n)
#     for i in num:
#         n1=num[-2:]+num[:-2]
#     print(n1)
# right2()

# def left2():
#     n=int(input("enter a number:"))
#     n1=""
#     num=str(n)
#     for i in num:
#         n1=num[2:]+num[:2]
#     print(n1)
# left2()

# def second_large():
#     l=list(map(int,input("enter the numbers:").split()))
#     l.sort()
#     print("second largest is",l[-2])
# second_large()

# def second_small():
#     l=list(map(int,input("Enter the numbers:").split()))
#     l.sort()
#     print("second smallest",l[1])
# second_small()

# def vowels():
#     w=input("enter the word:")
#     v="aeiouAEIOU"
#     count=0
#     for i in w:
#         if i in v:
#            count=count+1
#     print(count)
# vowels()

# def char_freq():
#     w=input("enter the word:")
#     d={}
#     for i in w:
#         d[i]=w.count(i)
#     print(d)
# char_freq()

# def rem_space():
#     w=input("enter:")
#     w1=""
#     for i in w:
#         if i!=" ":
#             w1=w1+i
#     print(w1)
# rem_space()

# def spl_char():
#     w=input("enter:")
#     s="~`!@#$%^&*()-_{}|\[]:;'/."
#     w1=""
#     for i in w:
#         if i not in s:
#             w1=w1+i
#     print(w1)
# spl_char()

# def anagram():
#     w1=input("enter:")
#     w2=input("enter:")
#     d1={}
#     d2={}
#     for i in w1:
#         d1[i]=w1.count(i)
#     for i in w2:
#         d2[i]=w2.count(i)
#     if d1==d2:
#         print("is an anagram")
#     else:
#         print("is not an anagram")
# anagram()

# def check_sort():
#     n=int(input("enter a number:"))
#     num=str(n)
#     l=len(num)
#     for i in range(l-1):
#         if num[i]>num[i+1]:
#             print("not sorted")
#             return
#     print("sorted")
# check_sort()

# def merge(a1,a2):
#     for i in a2:
#         a1.append(i)
#     print(a1)
# merge(a1=[1,2,3],a2=[4,5,6])

# def first_nr():
#     w=input("enter:")
#     w1=""
#     for i in w:
#         if i not in w1:
#             print(i)
#             break
# first_nr()

# def stack():
#     s=[]
#     while True:
#         print('Enter your choice')
#         print("1.Push")
#         print("2.Pop")
#         print("3.Peek")
#         print("4.display")
#         print("5.reverse")
#         print("6.exit")
#         c=int(input("enter your choice:"))
#         if c==1:
#             item=int(input("enter the element to be pushed:"))
#             s.append(item)
#             print("pushed")
#         elif c==2:
#             if s:
#                 s.pop()
#                 print("popped")
#         elif c==3:
#             if s:
#                 print(s[-1])
#         elif c==4:
#             print(s)
#         elif c==5:
#             print(s[::-1])
#         elif c==6:
#             exit()
#         else:
#             print("Invalid choice")
# stack()

# def rev_stack():
#     s=input("enter:")
#     stack=[]
#     for i in s:
#         stack.append(i)
#     rev=""
#     while stack:
#         rev=rev+stack.pop()
#     print(rev)
# rev_stack()

# def linear(l):
#     n=input("enter the element to be searched:")
#     found=False
#     for i in range(len(l)):
#         if l[i]==n:
#             print(n,"was found at positon",i)
#             found=True
#     if not found:
#         print("not found")
# linear("123455")

# def binary():
#     string=input("enter the string:")
#     n=input('enter the element to be searched:')
#     low=0
#     high=len(string)-1
#     while low<=high:
#         mid=(low+high)//2
#         if string[mid]==n:
#             print(n,"was found at position",mid)
#             return
#         elif n<string[mid]:
#             high=mid-1
#         elif n>string[mid]:
#             low=mid+1
#     else:
#         print("not found")
# binary()

# def bubble():
#     l=list(map(int,input("enter the elements:").split()))
#     swap=False
#     for i in range(len(l)):
#         for j in range(0,len(l)-i-1):
#             if l[j]>l[j+1]:
#                 l[j],l[j+1]=l[j+1],l[j]
#                 swap=True
#         if not swap:
#             break
#     print(l)
# bubble()

# def selection():
#     l=list(map(int,input("ENTER THE ELEMENTS:").split()))
#     n=len(l)
#     for i in range(n):
#         min_index = i
#         for j in range(i+1,n):
#             if l[j]<l[min_index]:
#                 min_index=j
#         l[i],l[min_index]=l[min_index],l[i]
#     print(l)
# selection()

# def right_angle():
#     for i in range(1,5):
#         for j in range(1,i+1):
#             print("*",end=" ")
#         print()
# right_angle()

# def rev_right_angle():
#     for i in range(4,0,-1):
#         for j in range(i,0,-1):
#             print("*",end="")
#         print()
# rev_right_angle()

# def pyramid():
#     n=4
#     for i in range(1,n+1):
#         for j in range(n-i):
#             print(" ",end=" ")
#         for k in range(2*i-1):
#             print("*",end=" ")
#         print()
# pyramid()
