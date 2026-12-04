print("===============================")
print("====== MI CALCULADORA =========")
print("===============================")
while True:
    print("")
    print("¿Que operación deseas hacer?")
    print("1. sumar")
    print("2. multiplicar")
    print("3. potencia")
    print("4. salir")
    print("-----------------------------")

    opción = input("Elige una opción")

    if opción == "1":
        num1 = input("Ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero: ")
        num2 = int(num2)
        print("El resultado de la suma es:", num1 + num2)

