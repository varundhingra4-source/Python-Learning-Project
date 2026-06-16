# a = (5, 2.3, 12, "srinathi", True, 11) // a is a tuple with different data types
# print(a)
# print(a[2])
# print(a[0:4])
# print(a[::-1])   # reverse the tuple
# print(len(a))

# # Purpose: This exercise introduces you to the fundamental building blocks of working with tuples: creating them, retrieving individual elements using index positions, and measuring their size using len(). These are the first skills you need before working with any tuple-based data.


# # Exercise 1: Basic Tuple Operations

# t = (10, 20, 30, 40)

# print("Tuple:", t)
# print("First element:", t[0])
# print("Last element:", t[-1])
# print("Length:", len(t))


# # Exercise 2: The Trailing Comma

# a = (5)      # Not a tuple
# b = (5,)     # Tuple

# print(type(a))
# print(type(b))


# Exercise 3: Tuple Repetition

t = (2,5,'Varun',30)
print(t*4)


# Exercise 4: Tuple Concatenation

t1 = (2,5,'Varun',30)
t2 = (1,3,'tuple',30.1)
result = t1 + t2
print(result)


# Exercise 5: Tuple Slicing

t = (10, 20, 30, 40, 50, 60)

print("First 3 elements:", t[:3])
print("Last 2 elements:", t[-2:])
print("Middle elements:", t[2:5])


# Exercise 6: Tuple Reversal

t = (1, 2, 3, 4, 5)
reverse_tuple = t[::-1]
print(reverse_tuple)


# Exercise 7: Counting

t = (1, 2, 3, 2, 4, 2, 5)
print("Count of 2:", t.count(2))

# OR

a= (2,3,4,"varun",5,5,5,6,7)
b= a.count(5)   #  count() method counts the number of occurrences of a specified value in the tuple. In this case, it counts how many times the value 2 appears in the tuple a and assigns that count to the variable b.
print(b)


# Exercise 8: Tuple Unpacking

student = ("Varun", 25, "Python")

name, age, course = student

print("Name:", name)
print("Age:", age)
print("Course:", course)


# Exercise 9: The Swap Trick

a = (2,5,'Varun',30)
b = (5,6,'Dhingra',31)
a,b=b,a
print("After Swap:", a, b)
print("Before Swap:", a, b)


# Exercise 10: Nested Tuple Access

a = ((1, 2, 3), (4, 5, 6), (7, 8, 9))
#  0        1        2
# 0 1 2  0 1 2 0 1 2
print(a[1][1])
print(a[2][1])
print(a[1][2])