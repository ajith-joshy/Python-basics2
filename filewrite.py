#to write contents into a file
f=open('p.txt','w') #if txt file already exists, it will erase the content inside the file
                    #else it creates anew empty file
f.write('python\n')
f.write('java\n')

f=open('k.txt','w')
f.write('C\n')
f.write('C++\n') 

f=open('l.txt','w')
content='''Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the 
            industry's standard dummy text ever since the 1500s, when an unknown printer took a galley of type
            and scrambled it to make a type specimen book. It has survived not only five centuries, but also the
             leap into electronic typesetting, remaining essentially unchanged. It was popularised in the 1960s
              with the release of Letraset sheets containing Lorem Ipsum passages, and more recently with desktop
               publishing software like Aldus PageMaker including versions of Lorem Ipsum.'''
f.write(content)