phonebook= {"john": 12345, 'jane': 54321,'1x1x1x1':1111}

print(phonebook)
name=input("enter name to search: ")
print('number: ', phonebook.get(name,'not found'))

dele=input("enter name to delete: ")
if dele in phonebook:
    del phonebook[dele]
    print(dele,'name deleted')
else:
    print("Name not found")

print(phonebook)