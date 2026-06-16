# Abstraction: Hiding Complex Details
# Abstraction shows only important features and hides internal details.

# Importing ABC and abstractmethod from abc module
from abc import ABC, abstractmethod

# Creating an abstract class Animal
class Animal(ABC):

    # Declaring an abstract method
    # Child classes must define this method
    @abstractmethod
    def speak(self):
        pass   # No code here, only declaration

# Creating Dog class which inherits Animal class
class Dog(Animal):

    # Defining the abstract method from Animal class
    def speak(self):
        print("Woof")   # Prints Woof

# Creating object of Dog class
dog = Dog()

# Calling speak method
dog.speak()