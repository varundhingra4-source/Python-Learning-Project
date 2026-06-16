#a= lambda x,y,z:x+y+z
#print(a(1,2,3))

# Calculator using Lambda Functions
# Lambda functions

# add = lambda a, b: a + b
# sub = lambda a, b: a - b
# mul = lambda a, b: a * b
# div = lambda a, b: a / b 
# square = lambda a: a * a

# # User input
# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))

# # Operations
# print("Addition:", add(num1, num2))
# print("Subtraction:", sub(num1, num2))
# print("Multiplication:", mul(num1, num2))
# print("Division:", div(num1, num2))

# # Square operation
# print("Square of first number:", square(num1))
# print("Square of second number:", square(num2))


#Exercise----------------------------------

# Write a Python program to sort tuples using Lambda
# tuple can not be sorted directly

a=(2,4,0,9,1)
b=list(a)
c=sorted(b,key=lambda x:x)
print("sorted",c)

# Write a Python program to square and cube every number in a given list of integers using Lambda

numbers = [1, 2, 3, 4, 5]
square = list(map(lambda x: x**2, numbers))
cube = list(map(lambda x: x**3, numbers))
print("Squares:", square)
print("Cubes:", cube)

# Write a Python program to count the even and odd numbers in a given list of integers using Lambda

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
even_count = len(list(filter(lambda x: x % 2 == 0, numbers)))
odd_count = len(list(filter(lambda x: x % 2 != 0, numbers)))
print("Even numbers count:", even_count)
print("Odd numbers count:", odd_count)

# Add two lists using map and lambda

list1 = [1, 2, 3]
list2 = [4, 5, 6]
result = list(map(lambda x, y: x + y, list1, list2))
print("Added List:", result)