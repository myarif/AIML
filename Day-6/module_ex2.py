# import datetime
# print('Today is: ',datetime.date.today())

# import datetime
# import inspect
# dtclasses = inspect.getmembers(datetime,inspect.isclass)
# print('All Classes inside datetime module')

# for n, func in dtclasses:
#     print(n)

# print('All functions inside datetime.date class')

# functions = inspect.getmembers(datetime.date,inspect.isbuiltin)
# for n, func in functions:
#     print(n)

# numbers=[10,20,30,40,50]
# for n in numbers:
#     print(n)

#--------------------------

# import os
# import inspect
# functions=inspect.getmembers(os,inspect.isbuiltin)
# for n, func in functions:
#     print(n)

#OR

# import os
# listDirs=os.listdir()
# for dir in listDirs:
#     print(dir)

#OR

# import os
# print(os.listdir())

#OR

import os
dirs=os.listdir()
for dr in dirs:
    print(dr)