import os

filepath=os.getcwd()
filename=input('Enter File Name to Read File: ')
fullpath=os.path.join(filepath,filename)
if(os.path.exists(fullpath)):

    file=open(fullpath,'r')
    content=file.read()
    print('File Content as follows')
    print(content)
    file.close()
else:
    print(f'No Such File {filename} exist')