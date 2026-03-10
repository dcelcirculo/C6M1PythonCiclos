menu = """
Restaurante el Buen Sabor
1. Hamburguesa
2. Pizza
3. Ensalada
4. Salchipapa
5. Perro Caliente
6. Salir
"""

print(menu)
opcion = 0
while opcion != 6:
    opcion = int(input("Ingrese una opción del menú: "))
    if opcion == 1:
        print("Has elegido Hamburguesa")
    elif opcion == 2:
        print("Has elegido Pizza")
    elif opcion == 3:
        print("Has elegido Ensalada")
    elif opcion == 4:
        print("Has elegido Salchipapa")
    elif opcion == 5:
        print("Has elegido Perro Caliente")
    elif opcion == 6:
        print("Gracias por visitar el Restaurante el Buen Sabor. ¡Hasta luego!")
        break
    else:
        print("Opción no válida. Por favor, elige una opción del menú.")
    print(menu)