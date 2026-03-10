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
total_hamburguesas = 0
total_pizza = 0
total_ensalada = 0
total_salchipapa = 0
total_perro_caliente = 0
while opcion != 6:
    print(menu)
    opcion = int(input("Ingrese una opcion del menu: "))
    if opcion == 1:
        print("Has elegido Hamburguesa")
        total += 20000
        total_hamburguesas += 1
    elif opcion == 2:
        print("Has elegido Pizza")
        total += 15000
        total_pizza += 1
    elif opcion == 3:
        print("Has elegido Ensalada")
        total += 4500
        total_ensalada += 1
    elif opcion == 4:
        print("Has elegido Salchipapa")
        total += 8000
        total_salchipapa += 1
    elif opcion == 5:
        print("Has elegido Perro Caliente")
        total += 12000
        total_perro_caliente += 1
    elif opcion == 6:
        print(f"Total Hamburguesas {total_hamburguesas} por un valor de ${total_hamburguesas*20000}")
        print(f"Total Pizza {total_pizza} por un valor de ${total_pizza*15000}")
        print(f"Total Ensaladas {total_ensalada} por un valor de ${total_ensalada*4500}")
        print(f"Total Salchipapa {total_salchipapa} por un valor de ${total_salchipapa*8000}")
        print(f"Total Perro Caliente {total_perro_caliente} por un valor de ${total_perro_caliente*12000}")
        print(f"El valor total de su cuenta es de: {total}")
        print("Gracias por visitar el Restaurante el Buen Sabor. ¡Hasta luego!")
        break
    else:
        print("Opción no válida. Por favor, elige una opción del menú.")
    
    