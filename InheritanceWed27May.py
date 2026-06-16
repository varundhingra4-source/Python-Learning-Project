

class Animal:                  # Creating a parent class named Animal
    
    def speak(self):           # Method named speak
        print("Animal speaks") # Prints this message

class Dog(Animal):             # Dog class inherits from Animal
    
    def speak(self):           # Overriding the parent class method
        print("Dog barks")     # Prints this message instead

dog = Dog()                    # Creating an object of Dog class

dog.speak()                    # Calling the speak() method
                                # Output: Dog barks

# ------------------------------------------------------

class A:              # Creating parent class A
    a = 22             # Variable 'a' belongs to class A

class B(A):           # Class B inherits properties of class A
    b = 33             # Variable 'b' belongs to class B

class C(B):           # Class C inherits properties of class B
    c = 44             # Variable 'c' belongs to class C

obj = C()             # Creating object 'obj' of class C

print(obj.a)          # Accessing variable 'a' from class A
print(obj.b)          # Accessing variable 'b' from class B
print(obj.c)          # Accessing variable 'c' from class C
# output 22
       # 33
       # 44
# ---------------------------------------------------------

class A:
    a=22
class B:
    b=33
class C(A,B):
    c=44
obj=B()
print(obj.b)  # output 33

# ---------------------------------------------------------

