# import os
# file_path=r'/Users/myarif/Desktop/AIML/Day-8/ourfiles/sample.txt'
# file=open(file_path,'w')
# content=input('Enter text to write in file: ')
# file.write(content)
# file.close()

##kalau nak ambik current working directory(CWD)
# import os
# filepath=os.getcwd()
# filename=input('Enter File Name to Create File: ')
# fullpath=os.path.join(filepath,filename)
# file=open(fullpath,'w')
# content=input('Enter text to write in file: ')
# file.write(content)
# print(f'File {filename} create at {fullpath} and content save in file')
# file.close()


##OR

# import os
# filepath='/Users/myarif/Desktop/AIML/Day-8/ourfiles'
# filename=input('Enter File Name to Create File: ')
# fullpath=os.path.join(filepath,filename)
# file=open(fullpath,'w')
# content=input('Enter text to write in file: ')
# file.write(content)
# print(f'File {filename} create at {fullpath} and content save in file')
# file.close()