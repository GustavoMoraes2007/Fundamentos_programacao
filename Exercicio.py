# programa calculadora com if-elif-else
# março de 2026

op = input("Digite 1-SOMA, 2-SUBTRAÇÃO, 3-MULTIPLICAÇÃO, 4-DIVISÃO, 5-POTENCIAÇÃO OU 6-RADICIAÇÃO")
op = int(op)

a = input("Encontre O 1º NÚMERO: ")
a = int(a)

b = input("Encontre O 2º NÚMERO: ")
b = int(b)

if(op == 1):
    print(a + b)
    
elif(op == 2):
    print(a - b)
    
elif(op == 3):
    print(a * b)
    
elif(op == 4):
    print(a / b)
    
elif(op == 5):
    print(a ** b)
    
elif(op == 6):
    print(a ** (1/2))

else:
    print("Digite uma opção valida")

input()