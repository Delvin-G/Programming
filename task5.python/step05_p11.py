def bigger(a, b):
    if a > b:
        return a
    else:
        return b

num1 = int(input("First number: "))
num2 = int(input("Second number: "))

print(f"The bigger number is {bigger(num1, num2)}")