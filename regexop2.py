#Match Function
s="hello python hello world"

import re
m=re.match(r'h[a-z]+',s)    #checks only at the beginning of the string
                                   #if match found it returns match object as response
                                   #else none
#print(m)
if m:
    print(m.group())

    print(m.span()) #returns start and end index position of matching word
    print(m.start())    #start index position
    print(m.end())  #end index position
else:
    print(m)    #none

#Search Function
# s="hello world hello python"
#
# import re
# m=re.findall(r'\bh[a-z]+\b',s)    #checks throughout entire string
#                                          #returns only one match
# if m:
#     print('in search',m.group())
# else:
#     print(m)

#Findall function
s="hello world hello python"
import re
m=re.findall(r'\bh[a-z]+\b',s)     #returns list of all matching words
print('in findall',m)

#Sub function
s='john@abc.com and mike@pqr.com'
import re
m=re.sub(r'@[a-z]+','@gmail',s)
print(m)

#Split function
s='1Python 2Java 3Php'
import re
m=re.split(r'\d',s)
print(m)