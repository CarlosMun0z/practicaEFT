#funciones

def mostrar_menu():
    print("============ MENU PRINCIPAL ============")
    print("1. Stock por categoría")
    print("2. Búsqueda de producto por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opción: "))
            if opcion < 1 or opcion > 6:
                raise ValueError
            else:
                return opcion
        except:
            print("ERROR: Ingrese una opcion válida (1-6)")


def stock_categoria(categoria, dic_productos, dic_ventas):
    count = 0
    for key, value in dic_productos.items():
        if value[1].lower)= == categoria.lower():
            for key2, value2 in dic_ventas.items():
                if key == key2:
                    count += value2[1]
    print(f"El stock disponible para {categoria} es: {count} unidades.")



#codigo principal
productos = {
    'P001': ['Capuccino Clásico', 'cafe', 'mediano', 'entera', False],
    'P002': ['Latte Vainilla', 'cafe', 'grande', 'descremada', True],
    'P003': ['Té Verde Helado', 'te', 'mediano', 'sin leche', False],
    'P004': ['Mocha Avellana', 'cafe', 'grande', 'entera', True],
    'P005': ['Chocolate Caliente', 'bebida', 'chico', 'entera', False],
    'P006': ['Té Chai Latte', 'te', 'mediano', 'descremada', True]}

ventas = {
    'P001': [2500, 15],
    'P002': [3200, 0],
    'P003': [2800, 10],
    'P004': [3500, 4],
    'P005': [2200, 7],
    'P006': [3100, 9]}
opcion = 99999999999999999

while opcion != 6:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        categoria = input("Ingrese la categoria a buscar: ")
        stock_categoria(categoria, productos, ventas)
