a = int(input("Enter the first no:"))
b = int(input("Enter the second no:"))
c = int(input("Enter the third no:"))

if a>=b and a>=c:
    print(f"The greater number is:{a}")
elif b>=a and b>=c:
    print(f"The greater number is:{b}")
elif c>=a and c>=b:
    print(f"The greater number is:{c}")