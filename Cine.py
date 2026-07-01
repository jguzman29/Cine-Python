peliculas = [
    {"nombre": "Batman", "genero": "Accion", "duracion": 150, "precio": 12000},
    {"nombre": "Spider-Man", "genero": "Accion", "duracion": 145, "precio": 11000},
    {"nombre": "Titanic", "genero": "Romance", "duracion": 180, "precio": 10000},
    {"nombre": "El Padrino", "genero": "Drama", "duracion": 175, "precio": 13000},
    {"nombre": "Matrix", "genero": "Ciencia Ficción", "duracion": 136, "precio": 12500},
    {"nombre": "Hachiko", "genero": "Drama", "duracion": 195, "precio": 14000},
    {"nombre": "Volver al Futuro", "genero": "Ciencia Ficción", "duracion": 116, "precio": 11500},
    {"nombre": "Scarface", "genero": "Accion", "duracion": 179, "precio": 15000}
]

print("=======================================")
print("     BIENVENIDO AL SISTEMA DE CINE     ")
print("=======================================\n")

encontrada = False

while not encontrada:
    busqueda = input("Ingrese el nombre de la película que desea buscar: ")
    
    for peli in peliculas:
        if peli["nombre"].lower() == busqueda.lower():
            encontrada = True  
            
            print(f"\n--- ¡Película Encontrada! ---")
            print(f"Nombre: {peli['nombre']} | Género: {peli['genero']}")
            print(f"Precio por boleta: ${peli['precio']}")
            print("-----------------------------")
            
            cant_boletas = int(input("\n¿Cuántas boletas desea comprar? (Máximo 10): "))
            while cant_boletas < 1 or cant_boletas > 10:
                print(" Error: Cantidad inválida. Solo puede comprar entre 1 y 10 boletas.")
                cant_boletas = int(input("Por favor, ingrese una cantidad válida: "))
                
            total_pagar = cant_boletas * peli["precio"]
            
            print("\n===============================")
            print("       RESUMEN DE COMPRA       ")
            print("===============================")
            print(f"Película: {peli['nombre']}")
            print(f"Cantidad: {cant_boletas} boletas")
            print(f"Total a pagar: ${total_pagar}")
            print("===============================\n")
            
           
            pago = int(input("¿Con cuánto dinero va a pagar el cliente?: $"))

            while pago < total_pagar:
                falta = total_pagar - pago
                print(f" Error: El dinero es insuficiente. Le hacen falta ${falta}.")
                pago = int(input("Por favor, ingrese un monto válido con el que va a pagar: $"))

            vuelto = pago - total_pagar

            print("\n===============================")
            print("       PAGO PROCESADO          ")
            print("===============================")
            print(f"Recibido: ${pago}")
            print(f"Total:    ${total_pagar}")
            print(f"Su vuelto: ${vuelto}")
            print("===============================")
            print("¡Gracias por su compra, disfrute la función! \n")
            break 
            
    if not encontrada:
        print(" Error: La película no se encuentra disponible. Intente de nuevo.\n")