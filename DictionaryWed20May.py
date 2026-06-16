d1={
    "Fname":"Varun",
    "Lname":"Dhingra",
    "Age":30,
    "City":"Prayagraj"
}
print(d1)
print(d1["Fname"])
print(d1["Lname"])
print(d1["Age"])
print(d1["City"])

# Adding a new key-value pair
d1["Occupation"]="Software Engineer"
print(d1)

# Deleting a key-value pair
del d1["City"]
print(d1)

# Modifying an existing value
d1["Occupation"]="Senior Software Engineer"
print(d1)

# Exercise 2: Dictionary Operations

d1={
    "Fname":"Varun",
    "Lname":"Dhingra",
    "Age":30,
    "City":"Prayagraj"
}

# Print keys
print(d1.keys())

# Print values
print(d1.values())

# Print items
print(d1.items())

# Check key exists
print("Fname" in d1)


# Exercise 3: Dictionary from Two Lists
# ============================================

keys = ["name", "age", "city"]
values = ["Varun", 30, "Prayagraj"]
data = dict(zip(keys, values))
print(data)

# another way to create a dictionary from two lists
keys = ["name", "age", "city"]
values = ["Varun", 30, "Prayagraj"]
data = {
    "name": "Varun",
    "age": 30,
    "city": "Prayagraj"
}
print(data)


# Exercise 4: Clear Dictionary
# ============================================

car = {
    "brand": "Honda",
    "model": "Amaze",
    "year": 2025
}
print("Before clear:", car)
car.clear()  # This will remove all key-value pairs from the dictionary, resulting in an empty dictionary.
print("After clear:", car)  # This will print an empty dictionary {} after clearing all key-value pairs.


# Exercise 5: Merge Dictionaries
# ============================================

d1={
    "Fname":"Varun",
    "Lname":"Dhingra",
    "Age":30,
    "City":"Prayagraj"
}
d2={
    "Occupation":"Software Engineer",
    "Experience":5
}
merged = d1 | d2
print(merged)

# OR

d3 = {**d1, **d2}  # Merge using unpacking # The ** operator is used to unpack the key-value pairs from both dictionaries d1 and d2, creating a new dictionary d3 that contains all the key-value pairs from both dictionaries. If there are any duplicate keys, the values from d2 will overwrite those from d1 in the resulting dictionary d3.
print(d3)

# Exercise 6: Access Nested Dictionary
# ============================================

student = {
    "name": "Varun",
    "marks": {
        "math": 90,
        "science": 85
    }
}

print(student["marks"]["math"])
print(student["marks"]["science"])


# Exercise 7: Access ‘history’ Key From a Nested Dictionary
# ============================================

sampleDict = {
    "class": {
        "student": {
            "name": "Mike",
            "marks": {
                "physics": 70,
                "history": 80
            }
        }
    }
}

print(sampleDict["class"]["student"]["marks"]["history"])

# Exercise 8: Initialize Dictionary with Default Values
#Given Input: keys = ["math", "science", "english", "history"] and default = 0
#Expected Output: {'math': 0, 'science': 0, 'english': 0, 'history': 0}

keys = ["math", "science", "english", "history"]
default = 0

student = dict.fromkeys(keys, default)

print(student)


# Exercise 9: Rename a Key of Dictionary

d1={
    "Fname":"Varun",
    "Lname":"Dhingra",
    "Age":30,
    "City":"Prayagraj"
}

# Rename key 'Fname' to 'Full_name'
d1["Full_name"] = d1.pop("Fname") # The pop() method is used to remove the key 'Fname' from the dictionary d1 and return its corresponding value. This value is then assigned to the new key 'Full_name', effectively renaming the key in the dictionary.
print(d1)


# Exercise 10: Delete a List of Keys

d1={
    "Fname":"Varun",
    "Lname":"Dhingra",
    "Age":30,
    "City":"Prayagraj"
}

d2 = ["Age", "City"]
for i in d2:
    d1.pop(i)

print(d1)