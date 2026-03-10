menu = """
Restaurante el Buen Sabor
1. Hamburguesa - $20.000
2. Pizza - $15.000
3. Ensalada - $4.500
4. Salchipapa - $8.000
5. Perro Caliente - $12.000
6. Salir
"""



opcion = 0
total = 0
while opcion != 6:
    print(menu)
    opcion = int(input("Ingrese una opcion del menu: "))
    if opcion == 1:
        print("Has elegido Hamburguesa")
        total += 20000
    elif opcion == 2:
        print("Has elegido Pizza")
        total += 15000
    elif opcion == 3:
        print("Has elegido Ensalada")
        total += 4500
    elif opcion == 4:
        print("Has elegido Salchipapa")
        total += 8000
    elif opcion == 5:
        print("Has elegido Perro Caliente")
        total += 12000
    elif opcion == 6:
        print(f"El valor total de su cuenta es de: {total}")
        print("Gracias por visitar el Restaurante el Buen Sabor. ¡Hasta luego!")
        break
    else:
        print("Opción no válida. Por favor, elige una opción del menú.")
    # print(menu)
    
    