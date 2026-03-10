# Dictionary & Set in Python 
# dictionary :-  is used to store data in key-value pairs. they are unordered, changeable and indexed. they do not allow duplicate members.
# set :- is used to store multiple items in a single variable. they are unordered, unchangeable and do not allow duplicate members.

# dictionary :- we can store different types of data in a dictionary. we can also store duplicate data in a dictionary. dictionary is mutable which means we can change the items in a dictionary.
info = {
    'name': 'Akhil',
    'age': 20,
    'height': 5.9,
    'is_student': True ,
    'subjects': ['Math', 'Science', 'English'],
    'topics': ('Python', 'Java', 'C++')
}
print(info)
print(type(info))
# accessing dictionary items
print(info['name']) # Akhil
print(info['age']) # 20
info['age'] = 21 # changing the value of the age key
info['gender'] = 'Male' # adding a new key-value pair to the dictionary
print(info) 

# nested dictionary :- a dictionary inside a dictionary
student = {
    'name': 'Akhil',
    'age': 20,
    'marks': {
        'Math': 90,
        'Science': 80,
        'English': 70
    }
}
print(student)
print(student['marks']['Math']) # 90 ; accessing the value of the Math key in the marks dictionary

# dictionary methods
print(info.keys()) # gives a list of all the keys in the dictionary
print(len(info)) # gives the number of key-value pairs in the dictionary
print(info.values()) # gives a list of all the values in the dictionary 

print(info.items()) # gives a list of all the key-value pairs in the dictionary as tuples
print(info.get('name')) # gives the value of the specified key, where 'name' is the key whose value we want to get
print(info['name']) # gives the value of the specified key, where 'name' is the key whose value we want to get
# the difference between get() and [] is that get() returns None if the key is not found in the dictionary, while [] raises a KeyError if the key is not found in the dictionary
info.update({'name': 'Sharma', 'age': 21}) # updates the value of the specified keys, where 'name' and 'age' are the keys whose values we want to update
print(info)


# set :- we can store different types of data in a set. we cannot store duplicate data in a set. set is unmutable which means we cannot change the items in a set.
fruits = {'apple', 'banana', 'orange', 'grape'} 
print(fruits)
print(type(fruits))
lengtgh = len(fruits) # gives the number of items in the set
print(length)
# empty set
empty_set = set() # we cannot create an empty set using empty curly braces {} because it will create an empty dictionary instead of an empty set
print(empty_set)

# set methods
fruits.add('kiwi') # adds an item to the set
fruits.remove('banana') # removes the specified item from the set, where 'banana' is the item to be removed
print(fruits) # {'apple', 'orange', 'grape', 'kiwi'}
fruits.pop() # removes a random item from the set

# set union and intersection
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
print(set1.union(set2)) # {1, 2, 3, 4, 5, 6, 7, 8} ; gives a set that contains all the items from both sets
print(set1.intersection(set2)) # {4, 5} ; gives a set that contains only the items that are present in both sets