# import os
# import inspect

# print('Current Directory',os.getcwd())

"""
functions = inspect.getmembers(os, inspect.isbuiltin)

print('All Function in os module')
for n, func in functions:
    print(n)
"""

#Create a folder inside current directory using Python

# import os
# cdir=os.getcwd()
# folder_name=input('Enter Folder Name to create: \t')
# folder_path=os.path.join(cdir,folder_name)
# if(os.path.exists(folder_path)):
#     print('Folder Already Exist')
# else:
#     os.makedirs(folder_path,exist_ok=True)
#     print(f'{folder_path} created at {folder_path}')

#Rename a folder
#os.rename(folder_name, 'renamed_folder)
# write code to rename a folder
#you will take folderName from user
#if it is exist, you will ask new name and rename it

