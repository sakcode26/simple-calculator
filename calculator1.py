print("hey! welcome to SAK Mini calcy. Perform the required operation")
y=int(input('enter number of operands'))

operands=[]
for i in range(y):
    x=float(input(f'enter number{i+1}'))
    operands.append(x)

z=int(input('enter operation you wanna perform  \n 1. Addition \n 2. Multiplication \n 3. Subtraction \n 4. Division\n'))

if z==1:
    print('result=',sum(operands))
elif z == 2:  # Multiplication
    result = 1
    for x in operands:
        result *= x
    print("Result =", result)

elif z == 3:  # Subtraction
    result = operands[0]
    for i in operands[1:]:
        result -= i
    print("Result =", result)

elif z == 4:  # Division
    result = operands[0]
    for i in operands[1:]:
        if i == 0:
            print("Error! Division by zero ❌")
            break
        result /= i
    else:  # this else runs only if loop completes without "break"
        print("Result =", result)

else:
    print("Invalid choice ❌")


    