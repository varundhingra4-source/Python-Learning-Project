# class A:
#     a = 22
#     def m1(self):
#         print("Varun")

# obj = A()
# print(obj.a)
# obj.m1()
# print (A.a)


# Example: Car Class (Blueprint)
class Car:

    # Class attribute (shared by all cars)
    wheels = 4

    # Constructor (used to create objects)
    def __init__(self, brand, model):
        self.brand = brand      # Instance attribute
        self.model = model      # Instance attribute

    # Method (action)
    def display_info(self):
        print(f"{self.brand} {self.model} has {self.wheels} wheels.")

# Creating objects
car1 = Car("Toyota", "Fortuner")
car2 = Car("Honda", "City")

# Calling method
car1.display_info()  # Toyota Fortuner has 4 wheels.
car2.display_info()  # Honda City has 4 wheels.