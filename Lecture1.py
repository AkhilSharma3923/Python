# variables and data types 

name = "akhil" #string
age = 20 #integer
height = 5.9 #float
# print("My name is", name)
# print("My age is", age)

# rules for identifiers
# 1. can only contain letters, digits and underscores
# 2. cannot start with a digit
# 3. cannot be a reserved keyword
# 4. should be meaningful


print(type(name))
print(type(age))
print(type(height))
a = True
print(type(a))
b = None
print(type(b))

# data types
# 1. string :- sequence of characters enclosed in single or double quotes
# 2. integer :- whole numbers without decimal point
# 3. float :- numbers with decimal point
# 4. boolean :- True or False  
# 5 None



# keywords :- reserved words in python that have special meaning and cannot be used as identifiers

# comments :- used to explain the code and make it more readable
# single line comment :- starts with # and continues till the end of the line
# multi line comment :- enclosed in triple quotes 




# types of operators
# a+b , where a and b are operands and + is the operator
# 1. arithmetic operators :- +, -, *, /, %, //, **
a = 10
b = 3
print(a + b) # addition
print(a - b) # subtraction
print(a * b) # multiplication
print(a / b) # division
print(a % b) # modulus ; gives the remainder
print(a // b) # floor division ; gives the quotient without the decimal part
print(a ** b) # exponentiation :- gives the result of a raised to the power of b
# 2. assignment operators :- =, +=, -=, *=, /=, %=, //=, **=
x = 10 # assignment operator
x += 5 # x = x + 5
print(x) # 15
 
# 3. comparison operators :- ==, !=, >, <, >=, <=
a = 10
b = 20
print(a == b) # equal to :- false
print(a != b) # not equal to :- true
print(a > b) # greater than :- false
print(a < b) # less than :- true
print(a >= b) # greater than or equal to :- false
print(a <= b) # less than or equal to :- true
# 4. logical operators :- and, or, not
x = True
y = False
print(x and y) # logical and :- false
print(x or y) # logical or :- true
print(not x) # logical not :- false
# 5. bitwise operators :- &, |, ^, ~, <<, >>    


# type conversion :- converting one data type to another automatically
a = 10 # integer
c = 15.5 # float
b = float(a) # converting integer to float

# type casting :- converting one data type to another explicitly
a = "10" # string
b = 2.06 # float
c = int(a) # converting string to integer
d = int(b) # converting float to integer


# input and output
# input :- used to take input from the user
name = input("Enter your name: ")
age = input("Enter your age: ")
print("My name is", name)
print("My age is", age) 