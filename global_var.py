x = "Awesome"

def my_func():
    global x, y
    x = "Fantastic"
    y = "teguh"
    print("Python is", x)

my_func()

print("Python is", x)
print("My name is", y)