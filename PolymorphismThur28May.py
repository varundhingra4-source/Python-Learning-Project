# Polymorphism: One Method, Different Behaviors
# Polymorphism means same method name can work differently for different objects.

class Cat:   # Creating a class named Cat

    def speak(self):   # Method named speak inside Cat class
        print("Meow")  # Prints Meow when called

class Dog:   # Creating a class named Dog

    def speak(self):   # Same method name speak inside Dog class
        print("Woof")  # Prints Woof when called

# Creating objects of Cat and Dog classes
animals = [Cat(), Dog()]

# Looping through each object in the list
for animal in animals:

    # Calling speak() method
    # Cat object gives "Meow"
    # Dog object gives "Woof"
    animal.speak()
# -------------------------------------------------------

# Polymorphism: One Method, Different Behaviors

class Cat:
    def speak(self):
        print("Meow")

class Dog:
    def speak(self):
        print("Woof")

animals = [Cat(), Dog()]

for animal in animals:
    animal.speak()   # Different behavior based on object type

# ----------------------
