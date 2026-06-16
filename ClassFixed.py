import random

class A:
    a = random.randint(1, 100)
    b = random.choice(['Apple', 'Banana', 'Cherry', 'Date'])
    
    def m1(self):
        print(f"Varun - Class attribute a: {self.a}")
    
    def m2(self):
        print(f"Favorite fruit: {self.b}")
    
    def greet(self, name):
        print(f"Hello {name}, welcome to class {self.__class__.__name__}!")

# Now create instance and call methods OUTSIDE the class
obj = A()
obj.m1()
obj.m2()
obj.greet("Rajesh")

# Create another instance
obj2 = A()
obj2.m1()
obj2.m2()
