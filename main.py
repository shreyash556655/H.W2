print("Hello! How are you?")
print("I am a calculator made by Shreyash Gaikwad")

while True:
    # take numbers
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    # choose operation
    op = input("Enter +, -, *, /: ")

    # calculation
    if op == "+":
        print("Answer:", a + b)

    elif op == "-":
        print("Answer:", a - b)

    elif op == "*":
        print("Answer:", a * b)

    elif op == "/":
        print("Answer:", a / b)

    else:
        print("Invalid operation")

    # ask to continue
    again = input("Do you want to calculate again? (yes/no): ")

    if again == "no":
        print("Thank you for using calculator 😊")
        break
