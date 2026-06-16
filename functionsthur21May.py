# def greet(name):
#     return "Hello, " + name
# print(greet("Varun"))

# def greet(name):
#     print( "Hello, " + name) # without return# This function prints a greeting message to the console
# greet("Varun")


# 1. Write a Python function to find the maximum of three numbers.

def number(a, b, c):
    if a >= b and a >= c:
        print(a)
    elif b >= a and b >= c:
        print(b)
    else:
        print(c)

number(10, 30, 15)

#OR using the method max()

def number(a, b, c):
    print(max(a, b, c))
number(10, 30, 15)

# 2. Write a Python function to sum all the numbers in a list.

def sum_list(numbers):
    total = 0
    for i in numbers:
        total = total + i
    return total

list1 = [1, 2, 3, 4, 5]

print("Sum =", sum_list(list1))

# 3. Write a Python function to multiply all the numbers in a list.

def multiply_list(numbers):
    result = 1
    for i in numbers:
        result = result * i
    return result

list1 = [1, 2, 3, 4]

print("Multiplication =", multiply_list(list1))

# 4. Write a Python function to calculate the factorial of a number.

def factorial(n):
    fact = 1

    for i in range(1, n + 1):
        fact = fact * i

    return fact

print("Factorial =", factorial(5))

# 5. Write a Python program to print the even numbers from a given list.

def even_numbers(numbers):
    print("Even numbers are:")

    for i in numbers:
        if i % 2 == 0:
            print(i)

list1 = [10, 15, 20, 25, 30, 35, 40]

even_numbers(list1)