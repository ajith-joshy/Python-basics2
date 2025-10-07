# s="""John is 18 and Sam is 30
#      Mike is 54 and Joseph is 80"""
#
# import re
# names=re.findall(r'[A-Z][a-z]+',s)
# print('Names:',names)
#
# ages=re.findall(r'[0-9]{2}',s)
# print("Ages:",ages)

s="abd abcd abccd abcccd abed"
import re
m=re.findall(r'abc?d',s)
print(m)