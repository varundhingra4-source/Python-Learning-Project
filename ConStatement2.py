# WAP to check the eligibility criteria for voting

age = int(input("Enter your age: "))
if age >= 21:
    print("You are eligible for voting.")
else:
    print("You are not eligible for voting.")
# ---------------------------------------------------------
age = int(input("Enter your age: "))
if age >= 21:
    print("You are eligible for voting.")
elif age>=18 and age<21:   
    print("You are eligible for voting but not participate in election")
else: print("You are not eligible for voting and participation in election.")
# ----------------------------------------------------------

# # WAP to find greatest of 3 numbers5
# a = 10
# b = 27
# c = 6

# if a > b and a > c:
#     print("a is greatest")
# elif b > a and b > c:
#     print("b is greatest")
# else:
#     print("c is greatest")

# # -----------------------------------------------------------

# # WAP to check whether 10 is divisible by both 2 and 4

# num = 10
# if num % 2 == 0 and num % 4 == 0:
#     print("10 is divisible by both 2 and 4")
# else:
#     print("10 is not divisible by both 2 and 4")

# # ------------------------------------------------------------

# # WAP to check whether 8 is divisible by either 3 or 4

# num = 8

# if num % 3 == 0 or num % 4 == 0:
#     print("8 is divisible by either 3 or 4")
# else:
#     print("8 is not divisible by either 3 or 4")

# # -------------------------------------------------------------

# # WAP to print Grades

# marks = int(input("Enter marks: "))

# if marks >= 76 and marks <= 100:
#     print("Grade A")
# elif marks >= 51 and marks <= 75:
#     print("Grade B")
# elif marks >= 26 and marks <= 50:
#     print("Grade C")
# elif marks >= 0 and marks <= 25:
#     print("Grade D")
# else:
#     print("Invalid Marks")

# # ---------------------------------------------------------------

# # WAP to check if a number is positive, negative, or zero

# num = int(input("Enter a number: "))

# if num > 0:
#     print("Positive Number")
# elif num < 0:
#     print("Negative Number")
# else:
#     print("Zero")

# # ----------------------------------------------------------------

# # WAP to check if a number is even or odd

# num = int(input("Enter a number: "))

# if num % 2 == 0:
#     print("Even Number")
# else:
#     print("Odd Number")

# # -----------------------------------------------------------------

# # WAP to find the maximum of three numbers

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))

# if a > b and a > c:
#     print("Maximum number is:", a)
# elif b > a and b > c:
#     print("Maximum number is:", b)
# else:
#     print("Maximum number is:", c)