# a=1
# while (a<=10):
#     print("Uncodemy")
#     a+=1

# Exercise 1: Print first 10 natural numbers using while loop

# a = 1
# while a <= 10:
#     print(a)
#     a += 1

# Exercise 2: Calculate sum of all numbers from 1 to a given number

# n = int(input("Enter a number: "))
# sum = 0
# i = 1

# while i <= n:
#     sum = sum + i
#     i += 1

# print("Sum is:", sum)

# Exercise 3: Print multiplication table of a given number

# num = int(input("Enter a number: "))
# i = 1

# while i <= 10:
#     print(num, "x", i, "=", num * i)
#     i += 1

# Exercise 4: Display numbers from a string using a loop

# str1 = "Pyt123hon456"

# for ch in str1:
#     if ch.isdigit():
#         print(ch)

# Exercise 5: Count the total number of digits in a number

# n = int(input("Enter a number: "))
# count = 0
# while n > 0:
#     n = n // 10
#     count += 1

# print("Total digits are:", count)

# aur
a=int(input("Enter a number"))
count=0
#  012345
while a!=0:
    a=a//10
    count=count+1
    
print(count)