# set_one={'laptop','airphone', 'ipad', 'mobile', 'headphone', 'laptop', 'ipad'}
# print('number of items in set_one are: ',len(set_one))
# for item in set_one:
#     print(item,end=" ")

#clear(): remove all the items from set
# set_one.clear()
# print('\nAfter Clear Number of items in set_one: ',len(set_one))
# for item in set_one:
#     print(item,end=" ")

#-------------------------------------------------------------
# set_one={'laptop','airphone', 'ipad', 'mobile', 'headphone'}
# print('number of items in set_one are: ',len(set_one))
# for item in set_one:
#     print(item,end=" ")
# #set.remove(item): Updates the set and removes item from set.
# set_one.remove('airphone')
# print('\nAfter removing one item from set: ',len(set_one))
# for item in set_one:
#     print(item,end=" ")

#union,intersection,difference
# set_one={100,200,300,500,700,900,150}
# set_two={100,400,700,1000,1300}
# set_three={5000,11000}
# #union
# print(f'set_one contains: {len(set_one)} item')
# print(set_one)
# print(f'set_two contains: {len(set_two)} item')
# print(set_two)
# unionset=set_one.union(set_two,set_three)
# print(f'Union of set_one and set_two and set_three contains: {len(unionset)} following items')

# print(unionset)

#intersection
set_one={100,200,300,500,700,900,150}
set_two={100,400,700,1000,1300}
print(f'set_one contains: {len(set_one)} item')
print(set_one)
print(f'set_two contains: {len(set_two)} item')
print(set_two)
newset=set_one.intersection(set_two)
print(f'Union of set_one and set_two and set_three contains: {len(newset)} following items')

print(newset)