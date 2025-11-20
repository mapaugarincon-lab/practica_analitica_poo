from figuras_geometricas import figuras_geometricas
from math import pi
from triangulo import area_triangulo
from cuadro import area_cuadrado
from rectangulo import area_rectangulo
from circulo import area_circulo
from cilindro import Cilindro 
from paralelograma import Paralelograma


while True:
    print("----- MENÚ DE ÁREAS -----")
    print("1. Área del círculo")
    print("2. Área del triángulo")
    print("3. Área del cuadrado")
    print("4. Área del rectángulo")
    print("5. Area cilindro")
    print("6. Área del paralelograma")
    print(". Salir")

    opcion = input("Elige una opción:  ")

    # CÍRCULO
    if opcion == "1":
        radio = float(input("Introduce el radio: "))
        print("Área del círculo =", area_circulo(radio))

    # TRIÁNGULO
    elif opcion == "2":
        base = float(input("Introduce la base: "))
        altura = float(input("Introduce la altura: "))
        print("Área del triángulo =", area_triangulo(base, altura))

    # CUADRADO
    elif opcion == "3":
        lado = float(input("Introduce el lado: "))
        print("Área del cuadrado =", area_cuadrado(lado))

    # RECTÁNGULO
    elif opcion == "4":
        base = float(input("Introduce la base: "))
        altura = float(input("Introduce la altura: "))
        print("Área del rectángulo =", area_rectangulo(base, altura))
    
    elif opcion == "5":
        radio = float(input("Introduce el radio del cilindro: "))
        altura = float(input("Introduce la altura del cilindro: "))

        obj = Cilindro (radio, altura)
        print("Área total del cilindro =", obj.area_cilindro())
    elif opcion == "6":
        base = float(input("Introduce la base del paralelograma: "))
        altura = float(input("Introduce la altura del paralelograma: "))

        obj = Paralelograma(base, altura)
        print("Área del paralelograma =", obj.area_paralelograma())

    # SALIR
    elif opcion == "5":
        print("Saliendo del programa...")
        break

    else:
        print("Opción no válida, intenta de nuevo.")

