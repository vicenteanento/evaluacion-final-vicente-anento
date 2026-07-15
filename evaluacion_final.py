def mostrar_menu():
    print("----- menu principal --------")
    print("1. agregar libro")
    print("2. buscar libro")
    print("3. eliminar libro")
    print("4. actualizar disponibilidad")
    print("5. mostrar libros")
    print("6. salir")
    print("-------------")
def leer_opcion():
    try:
        return int(input("seleccione una opción: "))
    except ValueError:
        return -1
def validar_titulo(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("error: el campo no puede estar vacío ni contener solo espacios.")
def validar_entero_mayor_igual_cero(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
            if valor >= 0:
                return valor
            print("error: debe ser un número entero mayor o igual que 0.")
        except ValueError:
            print("error: entrada inválida. ingrese un número entero.")
def validar_entero_mayor_cero(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
            if valor > 0:
                return valor
            print("error: debe ser un número entero mayor que 0.")
        except ValueError:
            print("error: entrada inválida. ingrese un número entero.")

def agregar_libro(biblioteca):
    print("--- agregar libro ---")
    titulo = validar_titulo("ingrese título del libro: ")
    copias = validar_entero_mayor_igual_cero("ingrese cantidad de copias: ")
    prestamo = validar_entero_mayor_cero("ingrese período de préstamo (en días): ")
    
    libro = {
        "titulo": titulo,
        "copias": copias,
        "prestamo": prestamo,
        "disponible": False  
    }
    biblioteca.append(libro)
    print(f"libro '{titulo}' agregado con éxito")

def buscar_libro(biblioteca, titulo):
    for i in range(len(biblioteca)):
        if biblioteca[i]["titulo"].lower() == titulo.lower():
            return i
    return -1

def actualizar_disponibilidad(biblioteca):
    for libro in biblioteca:
        if libro["copias"] >= 1:
            libro["disponible"] = True
        else:
            libro["disponible"] = False

def mostrar_libros(biblioteca):
    actualizar_disponibilidad(biblioteca)
    print("=== lista de libros ===")
    if not biblioteca:
        print("la biblioteca está vacía.")
        return
        
    for libro in biblioteca:
        estado = "disponible" if libro["disponible"] else "sin copias"
        print(f"título: {libro['titulo']}")
        print(f"copias: {libro['copias']}")
        print(f"préstamo: {libro['prestamo']}")
        print(f"estado: {estado}")
        print("**********************************")

def main():
    biblioteca = []
    while True:
        mostrar_menu()
        opcion = leer_opcion()
        
        if opcion == 1:
            agregar_libro(biblioteca)
        elif opcion == 2:
            titulo_buscar = input("ingrese el título a buscar: ")
            posicion = buscar_libro(biblioteca, titulo_buscar)
            if posicion != -1:
                libro = biblioteca[posicion]
                estado = "disponible" if libro["disponible"] else "sin copias"
                print(f"libro encontrado en la posición {posicion}:")
                print(f"título: {libro['titulo']} | Copias: {libro['copias']} | Estado: {estado}")
            else:
                print("libro no encontrado.")
        elif opcion == 3:
            titulo_eliminar = input("ingrese el título del libro a eliminar: ")
            posicion = buscar_libro(biblioteca, titulo_eliminar)
            if posicion != -1:
                libro_eliminado = biblioteca.pop(posicion)
                print(f"libro '{libro_eliminado['titulo']}' eliminado correctamente.")
            else:
                print(f"el libro '{titulo_eliminar}' no se encuentra registrado.")
        elif opcion == 4:
            actualizar_disponibilidad(biblioteca)
            print("disponibilidad actualizada para todos los libros.")
        elif opcion == 5:
            mostrar_libros(biblioteca)
        elif opcion == 6:
            print("gracias por usar el sistema. vuelva pronto")
            break
        else:
            print("opción inválida. intente ingresando un número del 1 al 6.")
if __name__ == "__main__":
    main()
