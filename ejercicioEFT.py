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
        if value[1].lower() == categoria.lower():
            for key2, value2 in dic_ventas.items():
                if key == key2:
                    count += value2[1]
    print(f"El stock disponible para {categoria} es: {count} unidades.")

def busqueda_precio(precio_min, precio_max, dic_productos, dic_ventas):
    lista_prod_precios = []
    for key, value in dic_ventas.items():
        if (value[0] >= precio_min and value[0] <= precio_max) and value[1] > 0:
            lista_prod_precios.append(f"{dic_productos[key][0]}_{dic_productos[key][1]}_{key}")
    if not lista_prod_precios:
        print("No hay productos que esten en el rango de precios")
    else:
        for datos in lista_prod_precios:
            print(f"{datos}")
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

    elif opcion == 2:
        while True:
            try:
                precio_min = int(input("Ingrese el precio minimo: "))
                precio_max = int(input("Ingrese el precio maximo: "))
                if precio_min < 0 or precio_max < 0:
                    raise ValueError
                if precio_min > precio_max:
                    print("El precio minimo no puede ser mayor al precio maximo")
                else:
                    break
            except ValueError:
                print("Debe ingresar valores enteros.")
            
            
        busqueda_precio(precio_min, precio_max, productos, ventas)
