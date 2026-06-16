# Exercise 1: Basic Set Operations

s1={12,12,12,12.5,5,5,5.5,"Varun",True}
print(s1)

s1.add("Dhingra")
print(s1)

s1.remove(12.5)
print(s1)

s1.discard(5.5)
print(s1)

# Exercise on Set Operations
# Exercise 2: Clear All Elements

s2={12,12,12,12.5,5,5,5.5,"Varun",True}
s2.clear()
print(s2)
print("After clear:", s2)

# Exercise 3: Find the Length of a Set

s2={12,12,12,12.5,5,5,5.5,"Varun",True}
print(len(s2))
print("Length of set:", len(s2))

# Exercise 4: Check if a Set is Empty

s2 = {12,12,12,12.5,5,5,5.5,"Varun",True}
if len(s2) == 0:
    print("Set is empty")
else:
    print("Set is not empty")


# Exercise 5: Union of Sets

s2 = {12,12,12,12.5,5,5,5.5,"Varun",True}
b = {3, 4, 5}
c = s2.union(b)
print("Union:", c)

# Exercise 6: Intersection of Sets

s2 = {12,12,12,12.5,5,5,5.5,"Varun",True}
b = {3, 4, 5}
c = s2.intersection(b)
print("Intersection:", c)

# Exercise 7: Difference of Sets

s1 = {12,12,12,12.5,5,5,5.5,"Varun",True}
s2 = {3, 4, 5}
s3 = s1.difference(s2)
print("Difference:", s3)

# Exercise 9: Find Max and Min

#s1 = {12,12,12,12.5,5,5,5.5,"Varun",True}  // This will raise an error because the set contains mixed data types (integers, floats, strings, and booleans), which cannot be compared to find a maximum or minimum value.
s1 = {12,12,12,12.5,5,5,5.5}  # This set contains only numeric values, so we can find the maximum and minimum without any issues.
print("Maximum:", max(s1))
print("Minimum:", min(s1))

# Exercise 10: Sum of Set Elements

#s1 = {12,12,12,12.5,5,5,5.5,"Varun",True}  # This will raise an error because the set contains mixed data types (integers, floats, strings, and booleans), which cannot be summed together.
s1 = {12,12,12,12.5,5,5,5.5}  # This set contains only numeric values, so we can calculate the sum without any issues.
print("Sum:", sum(s1))

# Difference Between remove() and discard()