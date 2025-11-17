def myfunction():
    print("This is my function")
myfunction()
myfunction()
myfunction()

# function with parameters

def students(name,age,gender):
    print(f"Student Name: {name}")
    print(f"Student Age: {age}")
    print(f"Student Gender: {gender}")
students("John",25,"Male")
students("John",25,"Male")

# function with return value
def add_numbers(a,b):
    return a+b
result = add_numbers(10,20)
print(result)