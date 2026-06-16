# Original List
a = [12, 12.5, "Varun", True, 12]

# Exercise 1: Perform Basic List Operations
print("Original List:", a)
print("First Element:", a[0])
print("Third Element:", a[2])
print("Length of List:", len(a))

# Exercise 2: Perform List Manipulation
a.append(100)
print("After Append:", a)

a.insert(2, 300)
print("After Insert:", a)

a.remove(True)
print("After Remove:", a)

# Exercise 3: Sum and Average of All Numbers in a List
sum1 = 0
count = 0

for i in a:
    if type(i) == int or type(i) == float:
        sum1 = sum1 + i
        count += 1

average = sum1 / count

print("Sum =", sum1)
print("Average =", average)

# Exercise 4: Find Maximum and Minimum from List
num_list = [12, 12.5, 300, 600, 12]

print("Maximum =", max(num_list))
print("Minimum =", min(num_list))

# Exercise 5: Calculate the Product of All Elements
product = 1

for i in num_list:
    product = product * i

print("Product =", product)

# Exercise 6: Count Even and Odd Numbers
even = 0
odd = 0

for i in num_list:
    if type(i) == int:
        if i % 2 == 0:
            even += 1
        else:
            odd += 1

print("Even Numbers =", even)
print("Odd Numbers =", odd)

# Exercise 7: Reverse a List
num_list.reverse()
print("Reversed List:", num_list)

# Exercise 8: Sort a List of Numbers
num_list.sort()
print("Sorted List:", num_list)

# Exercise 9: Create a Copy of a List
copy_list = num_list.copy()
print("Copied List:", copy_list)

# Exercise 10: Combine Two Lists
b = [700, 800, 900]

combined = num_list + b

print("Combined List:", combined)