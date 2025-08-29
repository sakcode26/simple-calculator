print("hey! welcome to SAK Mini calcy. Perform the required operation")
y=int(input('enter number of operands'))

operands=[]
for i in range(y):
    x=float(input(f'enter number{i+1}'))
    operands.append(x)

z=int(input('enter operation you wanna perform  \n 1. Addition \n 2. Multiplication \n 3. Subtraction \n 4. Division\n'))

if z==1:
    print(sum(operands))
    