# string :- sequence of characters enclosed in single or double quotes
str1 = 'Hello'
str2 = "World"
# \n :- new line character
str3 = 'Hello\nWorld'
print(str1)
print(str2)
print(str3)

# basic operations on strings
str1 = 'Hello'
str2 = 'World'
print(str1 + str2) # concatenation :- HelloWorld
# length of a string
print(len(str1)) # 5
print(len(str2)) # 5

# indexing 
# akhil :- 0 1 2 3 4
str = 'akhil'
print(str[0]) # a
print(str[1]) # k
print(str[2]) # h

# slicing : - extracting a portion of the string
str = 'akhil'
print(str[0:3]) # akh ; start index is inclusive and end index is exclusive
# slicing negative indexing
str = 'akhil' :-  -5 -4 -3 -2 -1


# string function 
str = 'hello world'
print(str.upper()) # HELLO WORLD
print(str.lower()) # hello world
print(str.capitalize()) # Hello world
str.endwith('world') # True
str.startswith('hello') # True
str.replace('world', 'python') # hello python
str.find('o') # 4 ; gives the index of the first occurrence of the substring
str.count('o') # 2 ; gives the number of occurrences of the substring




# conditional statements :- used to perform different actions based on different conditions
age = 20
if age >= 18:
    print("You are an adult")
    elif age >= 13:
        print("You are a teenager")
    else:
        print("You are a child")
        