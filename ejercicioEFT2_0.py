#definicion de funciones

def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Stock por categoria")
    print("2. Busqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opcion (1-6): "))
            if  opcion < 1 or opcion > 6:
                raise ValueError
            else:
                return opcion
        except ValueError:
            print("Error: Ingrese una opcion valida (1-6).")
            
def stock_categoria(categoria, dic_productos, dic_ventas):
    count = 0
    for key, value in dic_productos.items():
        if value[1].lower() == categoria.lower():
            count += dic_ventas[key][1]
    print(f"El stock total de {categoria.lower()} es: {count}.")

def busqueda_precio(precio_min, precio_max, dic_productos, dic_ventas):
    lista_productos = []
    for key, value in dic_ventas.items():
        if (value[0] >= precio_min and value[0] <= precio_max) and value[1] != 0:
            lista_productos.append(f"{dic_productos[key][0]}--{key}")
    if not lista_productos:
        print("No hay productos en ese rango de precio.")
    else:
        lista_productos.sort()
        print(f"Productos en el rango de precio {precio_min} - {precio_max}\n{lista_productos}")
    
def buscar_codigo(codigo_buscar, dic_productos, dic_ventas):
    if codigo_buscar.upper() in dic_productos and codigo_buscar.upper() in dic_ventas:
        return True
    else:
        return False

def actualizar_precio(codigo_buscar, nuevo_precio, dic_productos, dic_ventas):
    if buscar_codigo(codigo_buscar, dic_productos, dic_ventas):
        dic_ventas[codigo_buscar.upper()][0] = nuevo_precio
        return True
    else:
        return False

def validar_codigo(codigo, dic_productos, dic_ventas):
    if codigo.strip() != "" and codigo not in dic_productos and codigo not in dic_ventas:
        return True
    else:
        return False

def validar_nombre_producto(nombre_producto):
    if nombre_producto.strip() != "":
        return True
    else:
        return False

def validar_categoria(categoria):
    if categoria.strip() != "":
        return True
    else:
        return False

def validar_tamano(tamano):
    if tamano.lower() in ["chico", "mediano", "grande"]:
        return True
    else:
        return False

def validar_tipo_leche(tipo_leche):
    if tipo_leche.strip() != "":
        return True
    else:
        return False

def validar_es_temporada(es_temporada):
    if es_temporada in ["s", "n"]:
        return True
    else:
        return False

def validar_precio(precio_producto):
    if precio_producto > 0:
        return True
    else:
        return False

def validar_stock_disponible(stock_producto):
    if stock_producto >= 0:
        return True
    else:
        return False

def agregar_producto(codigo_producto, nombre_producto, categoria_producto, tamano_producto, tipo_leche, es_temporada, precio_producto, stock, dic_productos, dic_ventas):
    if codigo_producto not in dic_productos and codigo_producto not in dic_ventas:
        lista_productos = [nombre_producto.capitalize(), categoria_producto.lower(), tamano_producto.lower(), tipo_leche.lower(), True if es_temporada == "s" else False]
        lista_ventas = [precio_producto, stock]
        dic_productos[codigo_producto.upper()] = lista_productos
        dic_ventas[codigo_producto.upper()] = lista_ventas
        return True
    else:
        return False

def eliminar_producto(codigo, dic_productos, dic_ventas):
    if buscar_codigo(codigo, dic_productos, dic_ventas):
        del dic_productos[codigo.upper()]
        del dic_ventas[codigo.upper()]
        return True
    else:
        return False

#codigo principal
productos = {
    'P001': ['Capuccino Clásico', 'cafe', 'mediano', 'entera', False],
    'P002': ['Latte Vainilla', 'cafe', 'grande', 'descremada', True],
    'P003': ['Té Verde Helado', 'te', 'mediano', 'sin leche', False],
    'P004': ['Mocha Avellana', 'cafe', 'grande', 'entera', True],
    'P005': ['Chocolate Caliente', 'bebida', 'chico', 'entera', False],
    'P006': ['Té Chai Latte', 'te', 'mediano', 'descremada', True],
}

ventas = {
    'P001': [2500, 15],
    'P002': [3200, 0],
    'P003': [2800, 10],
    'P004': [3500, 4],
    'P005': [2200, 7],
    'P006': [3100, 9],
}

opcion = 99999999999999999999

while opcion != 6:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        print("STOCK POR CATEGORIA")
        if not productos:
            print("No hay productos para buscar en el registro.")
        else:
            while True:
                categoria = input("Ingrese la categoria del producto: ")
                if categoria.strip() == "":
                    print("Error: Categoria ingresada invalida.")
                else:
                    break
            stock_categoria(categoria, productos, ventas)

    elif opcion == 2:
        print("BUSQUEDA DE PRODUCTOS POR RANGO DE PRECIO")
        if not productos:
            print("No hay productos para buscar en el registro.")
        else:
            while True:
                try:
                    precio_min = int(input("Ingrese el precio minimo del producto: "))
                    precio_max = int(input("Ingrese el precio maximo del producto: "))
                    if precio_min < 0 or precio_max < 0:
                        raise ValueError
                    else:
                        break
                except ValueError:
                    print("Error: Debe ingresar valores enteros.")
            if precio_min <= precio_max:
                busqueda_precio(precio_min, precio_max, productos, ventas)
            else:
                print("Error: El precio minimo no puede ser mayor que el precio maximo.")
    elif opcion == 3:
        print("ACTUALIZAR PRECIO DE PRODUCTO")
        if not productos:
            print("No hay productos para actualizar su precio en el registro.")
        else:
            while True:
                while True:
                    codigo_buscar = input("Ingrese el codigo del producto a cambiar precio: ")
                    if codigo_buscar.strip() != "":
                        break
                    else:
                        print("Error: Codigo ingresado invalido.")
                while True:
                    try:
                        precio_nuevo = int(input("Ingrese el precio nuevo: "))
                        if precio_nuevo < 0:
                            raise ValueError
                        else:
                            break
                    except ValueError:
                        print("Error: Precio ingresado invalido (numero mayor a cero).")
                precio_actualizado = actualizar_precio(codigo_buscar, precio_nuevo, productos, ventas)
                if precio_actualizado:
                    print("Precio actualizado.")
                else:
                    print("El codigo no existe.")
                while True:
                    actualizar_otro = input("¿Desea actualizar otro precio (s/n)? ").lower()
                    if actualizar_otro in ["s", "n", "si", "no"]:
                        break
                    else:
                        print("Error: Respuesta invalida (s/n).")
                if actualizar_otro in ["n", "no"]:
                        break

    elif opcion == 4:
        print("AGREGAR PRODUCTO")
        while True:
            codigo = input("Ingrese el codigo del producto: ")
            if validar_codigo(codigo, productos, ventas):
                print("Codigo aceptado.")
                break
            else:
                print("Error: Codigo invalido.")
        while True:
            nombre = input("Ingrese el nombre del producto: ")
            if validar_nombre_producto(nombre):
                print("Nombre aceptado.")
                break
            else:
                print("Error: Nombre invalido.")
        while True:
            categoria = input("Ingrese la categoria del producto: ")
            if validar_categoria(categoria):
                print("Categoria aceptada.")
                break
            else:
                print("Error: Categoria invalida.")
        while True:
            tamano = input("Ingresa el tamano del producto: ")
            if validar_tamano(tamano):
                print("Tamano aceptado.")
                break
            else:
                print("Error: Tamano invalido.")
        while True:
            tipo_leche = input("Ingrese el tipo de leche del producto: ")
            if validar_tipo_leche(tipo_leche):
                print("Tipo de leche aceptada.")
                break
            else:
                print("Error: Tipo de leche invalida.")
        while True:
            es_temporada = input("Ingrese si es temporada del producto (s/n): ")
            if validar_es_temporada(es_temporada):
                print("Temporada aceptada.")
                break
            else:
                print("Error: Temporada invalida.")
        while True:
            try:
                precio = int(input("Ingrese el precio del producto: "))
                if validar_precio(precio):
                    print("Precio aceptado.")
                    break
                else:
                    raise ValueError
            except ValueError:
                print("Error: Precio ingresado invalido.")
        while True:
            try:
                stock = int(input("Ingrese el stock del producto: "))
                if validar_stock_disponible(stock):
                    print("Stock aceptado.")
                    break
                else:
                    print("Error: Stock ingresado invalido.")
            except ValueError:
                print("Error: Stock ingresado invalido (stock mayor a cero)")
        producto_agregado = agregar_producto(codigo,nombre,categoria,tamano,tipo_leche,es_temporada,precio,stock,productos,ventas)
        if producto_agregado:
            print("Producto agregado.")
        else:
            print("Error: El codigo ya existe.")

    elif opcion == 5:
        print("ELIMINAR PRODUCTO")
        if not productos:
            print("No hay productos para eliminar en el registro.")
        else:
            while True:
                codigo_eliminar = input("Ingrese el codigo a eliminar: ")
                if codigo_eliminar.strip() != "":
                    producto_eliminado = eliminar_producto(codigo_eliminar, productos, ventas)
                    if producto_eliminado:
                        print("Producto eliminado.")
                    else:
                        print("Error: El codigo no existe.")
                    break
                else:
                    print("Error: Codigo ingresado invalido.")
    elif opcion == 6:
        print("Programa finalizado.")
