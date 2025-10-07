def file_write():
    file_name=input("File name:")
    f=open(file_name,'w')
    content=input("Enter the content:")
    f.write(content)
    f.close()

def file_read():
    file_name=input("File name:")
    f=open(file_name,'r')
    s=f.read()
    print(s)
    f.close()

def file_append():
    file_name=input("File name:")
    f=open(file_name,'a')
    content=input("Enter the content:")
    f.write(content)
    f.close()

def word_search():
    file_name=input("File name:")
    f=open(file_name,'r')
    word=input("Enter the word to be found:")
    p=f.read()
    if word in p:
        print(word,"is Found")
    else:
        print(word,"is not found")
    f.close()

def file_delete():
    file_name=input("File name:")
    import os
    os.remove(file_name)

while 1:
    print("MENU driven file options:")
    print("1.Write file")
    print("2.Read file")
    print("3.Append file")
    print("4.Search a word in file")
    print("5.Delete a file")
    print("6.Exit")

    ch=int(input("Enter the choice:"))

    if ch==1:
        file_write()
    elif ch==2:
        file_read()
    elif ch==3:
        file_append()
    elif ch==4:
        word_search()
    elif ch==5:
        file_delete()
    else:
        exit()