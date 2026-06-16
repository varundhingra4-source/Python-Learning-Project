def a():
    print("This is function a")

a()
def a(num, num2, num3, num4):
    print(num)
    print(num2)
    print(num3)
    print(num4)
    a(1, 2, 3, 4) # This will raise a TypeError because the function a is defined to take exactly 4 arguments, but 4 arguments are provided when calling it. The correct way to call the function would be a(1, 2, 3, "Hello") with all four arguments.  
