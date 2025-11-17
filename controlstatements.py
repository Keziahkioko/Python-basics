# if// else statement
num=int(input("Enter a number:"))

if num%2==0:
    print(f"{num} is an even number")
else:
    print(f"{num} is an odd number")


# if elif else statemnt
marks=int(input("Enter your marks:"))
if 80 <= marks <= 100:
    print(f"{marks} is an A")
elif 79 <= marks <= 60:
    print(f"{marks} is a B")
elif 59 <= marks <= 50:
    print(f"{marks} is a C")
elif 49 <= marks <= 40:
    print(f"{marks} is a D")
elif 39 <= marks <= 30:
    print(f"{marks} is a E")
else:
    print(f"{marks} is a F")
