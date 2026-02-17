#creating an empty list
my_list = []

#appending element in the list
my_list.append (10)
my_list.append (20)
my_list.append (30)
my_list.append (40)
print(f'Appended list: {my_list}')

#Inserting the value 15 at the 2 position
my_list.insert(1, 15)
print(f'Inserted list: {my_list}')

#Extending the list
my_list.extend([50, 60, 70])
print(f'Extended list: {my_list}')

#Removing the last element
my_list.pop()
print(f'Popped list: {my_list}')

#Sorting the list
my_list.sort()
print(f'Sorted list: {my_list}')

#Fing and print index of 30
index_30 = my_list.index(30)
print(f'Index of 30: {index_30}')

