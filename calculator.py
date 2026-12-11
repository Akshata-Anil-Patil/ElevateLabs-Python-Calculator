# Python Calculator CLI App

# Addition
def add(a,b):
    return a+b

# Subtraction
def subtract(a,b):
    return a-b

# Multiplication
def multiply(a,b):
    return a*b

# Division
def divide(a,b):
    if b==0:
        return "Error: can't divide by zero"
    return a/b


while True:
    print("\n=========PYTHON CALCULATOR ")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice=input("Enter your choice:")

    if choice=="5":
        print("Thank you for using calculator!")
        break


    elif choice not in ["1","2","3","4"]:
        print("Invalid choice! Please select between 1 and 5.")
        continue

    try:
        x=float(input("Enter first number:"))
        y=float(input("Enter second number:"))

    except ValueError:
        print("Invalid input! Please enter number only.")
        continue

    if choice=="1":
        result=add(x,y)
        print(f"Result: {result:.2f}")

    elif choice=="2":
        result=subtract(x,y)
        print(f"Result: {result:.2f}")

    elif choice=="3":
        result=multiply(x,y)
        print(f"Result: {result:.2f}")
    
    elif choice=="4":
        result=divide(x,y)

        if isinstance(result,(int,float)):
            print(f"Result: {result:.2f}")
        else:
            print("Result:",result)
                 
         
