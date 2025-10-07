#Given a string
s='sat pat cat rat mat bat'

#Find all words starting with s,p or r and ends at 'at'
import re
m=re.findall(r'[spr]at',s)
print(m)

#Find all words starting with except s,p or r and ends at 'at'
import re
m=re.findall(r'[^spr]at',s)
print(m)

#Given a string
s="the quick brown fox jumps over the lazy dog"
#find 3,4 or 5 letter words from the string
import re
m=re.findall(r'[a-z]{3,5}',s)
print(m)

#Given a string
s='123 1234 12345 123456 1234567 12345678'
#find 3,4 or 5 digit numbers from the string
import re
m=re.findall(r'\b\d{3,5}\b',s)
print(m)

s="hello world #hello#world 1hello2world3 hello:world hello world _hello_world"
import re
m=re.findall(r'\bhello\b',s)
print(m)