# List & Tuple in Python
# list :- list is a collection of items which are ordered and changeable. It allows duplicate members.
# tuple :- tuple is a collection of items which are ordered and unchangeable. It allows duplicate members.

# List :- we cam store different types of data in a list. We can also store duplicate data in a list. List is mutable which means we can change the items in a list.
marks = [90, 80, 70, 60, 50]
student= ['Akhil', 20, 5.9, True]

print(marks)
print(type(marks))
print(student)
print(type(student))
# accessing list items
print(marks[0]) # 90
print(marks[1]) # 80

student[0] = 'Sharma'   # changing the value of the first item in the list
print(student) # ['Sharma', 20, 5.9, True]

# list slicing :- extracting a portion of the list
print(marks[0:3]) # [90, 80, 70] ; start index is inclusive and end index is exclusive


# list methods
marks.append(40) # adds an item to the end of the list
print(marks) # [90, 80, 70, 60, 50, 40]
marks.sort() # sorts the list in ascending order
marks.sort(reverse=True) # sorts the list in descending order
print(marks) 
marks.reverse() # reverses the order of the list
print(marks) 

marks.insert(2, 75) # inserts an item at a specified index, where 2 is the index and 75 is the item to be inserted
list.remove(60) # removes the first occurrence of the specified item
print(marks) # [90, 80, 75, 70, 50, 40]
marks.pop() # removes the last item from the list
print(marks) # [90, 80, 75, 70, 50]
marks.pop(2) # removes the item at the specified index, where 2 is the index of the item to be removed
print(marks) # [90, 80, 70, 50]



# tuple :- we can store different types of data in a tuple. We can also store duplicate data in a tuple. Tuple is immutable which means we cannot change the items in a tuple.
student = ('Akhil', 20, 5.9, True)
print(student)
print(type(student)) 
# accessing tuple items
print(student[0]) # Akhil

# tuple methods
print(student.count('Akhil')) # 1 ; gives the number of occurrences of the specified item
print(student.index(20)) # 1 ; gives the index of the first occurrence of the

# problem 1
movies = []

mov1 = input("Enter the name of the first movie: ")
mov2 = input("Enter the name of the second movie: ")
mov3 = input("Enter the name of the third movie: ")

movies.append(mov1)
movies.append(mov2)
movies.append(mov3)
print(movies)

# check plaindrome list using copy
list1 = [1, 2, 3, 2, 1]
list2 = list1.copy() # creates a copy of the list
list2.reverse() # reverses the order of the list
if list1 == list2:
    print("The list is a palindrome")
else:
    print("The list is not a palindrome")