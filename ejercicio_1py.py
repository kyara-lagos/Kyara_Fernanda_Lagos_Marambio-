

def validar_codigo(codigo):
    return isinstance(codigo, str) and len(codigo.strip()) > 0


def validar_nombre(nombre):
    return isinstance(nombre, str) and len(nombre.strip()) > 0


def validar_categoria(categoria):
    return isinstance(categoria, str) and len(categoria.strip()) > 0


def validar_subcategoria(subcategoria):
    return isinstance(subcategoria, str) and len(subcategoria.strip()) > 0


def validar_marca(marca):
    return isinstance(marca, str) and len(marca.strip()) > 0


def validar_pais_origen(pais):
    return isinstance(pais, str) and len(pais.strip()) > 0


def validar_es_electrica(valor):
    """Retorna True si es 's'/'n' (sin distinguir mayúsculas) o booleano."""
    if isinstance(valor, bool):
        return True
    if isinstance(valor, str):
        return valor.strip().lower() in ("s", "n")
    return False


def validar_precio(precio):
    """Número entero estrictamente mayor que cero."""
    return isinstance(precio, int) and not isinstance(precio, bool) and precio > 0


def validar_unidades(unidades):
    """Número entero mayor o igual a cero."""
    return isinstance(unidades, int) and not isinstance(unidades, bool) and unidades >= 0



def leer_opcion():
    """Lee y valida una opción entera entre 1 y 6 sin usar while True."""
    opcion = 0
    opcion_valida = False

    while not opcion_valida:
        entrada = input("Ingrese opción: ").strip()
        try:
            opcion = int(entrada)
            if 1 <= opcion <= 6:
                opcion_valida = True
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")

    return opcion


def buscar_codigo(diccionario, codigo):
    """Recorre el diccionario y retorna True si el código existe, si no False."""
    codigo_norm = codigo.strip().upper()
    for clave in diccionario:
        if clave.upper() == codigo_norm:
            return True
    return False


def unidades_categoria(herramientas, bodega, categoria):
    """Suma las unidades en bodega de todas las herramientas de una categoría."""
    cat_objetivo = categoria.strip().lower()
    total = 0

    for codigo, datos in herramientas.items():
        if datos[1].strip().lower() == cat_objetivo and codigo in bodega:
            total += bodega[codigo][1]

    print(f"El total de unidades disponibles es: {total}")


def busqueda_precio(herramientas, bodega, p_min, p_max):
    """Muestra herramientas en [p_min, p_max] con stock != 0 ordenadas por nombre."""
    resultados = []

    for codigo, datos_bodega in bodega.items():
        precio, unidades = datos_bodega[0], datos_bodega[1]
        if p_min <= precio <= p_max and unidades != 0 and codigo in herramientas:
            nombre = herramientas[codigo][0]
            resultados.append(f"{nombre}--{codigo}")

    if not resultados:
        print("No hay herramientas en ese rango de precios.")
    else:
        resultados.sort(key=lambda item: item.split("--", 1)[0].lower())
        print(f"Las herramientas encontradas son: {resultados}")


def actualizar_precio(bodega, codigo, nuevo_precio):
    """Actualiza el precio si el código existe; retorna True o False."""
    codigo_norm = codigo.strip().upper()
    if not buscar_codigo(bodega, codigo_norm):
        return False

    bodega[codigo_norm][0] = nuevo_precio
    return True


def agregar_herramienta(
    herramientas,
    bodega,
    codigo,
    nombre,
    categoria,
    subcategoria,
    marca,
    pais_origen,
    es_electrica,
    precio,
    unidades,
):
    codigo_norm = codigo.strip().upper()
    if buscar_codigo(herramientas, codigo_norm) or buscar_codigo(bodega, codigo_norm):
        return False

    if isinstance(es_electrica, str):
        es_electrica_bool = es_electrica.strip().lower() == "s"
    else:
        es_electrica_bool = bool(es_electrica)

    herramientas[codigo_norm] = [
        nombre.strip(),
        categoria.strip(),
        subcategoria.strip(),
        marca.strip(),
        pais_origen.strip(),
        es_electrica_bool,
    ]
    bodega[codigo_norm] = [precio, unidades]
    return True


def eliminar_herramienta(herramientas, bodega, codigo):
    """Elimina el registro en ambos diccionarios si existe; retorna True o False."""
    codigo_norm = codigo.strip().upper()
    if not buscar_codigo(herramientas, codigo_norm):
        return False

    herramientas.pop(codigo_norm, None)
    bodega.pop(codigo_norm, None)
    return True


def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramienta")
    print("4. Agregar herramienta")
    print("5. Eliminar herramienta")
    print("6. Salir")
    print("=====================================")


def solicitar_rango_precios():
    p_min = 0
    p_max = 0
    rango_valido = False

    while not rango_valido:
        try:
            p_min = int(input("Ingrese precio mínimo: ").strip())
            p_max = int(input("Ingrese precio máximo: ").strip())
            if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                rango_valido = True
            else:
                print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")
        except ValueError:
            print("Debe ingresar valores enteros")

    return p_min, p_max


def manejar_opcion_3(bodega):
    continuar = "s"

    while continuar == "s":
        codigo = input("Ingrese código de la herramienta: ").strip().upper()

        try:
            nuevo_precio = int(input("Ingrese nuevo precio: ").strip())
        except ValueError:
            print("Debe ingresar un número entero mayor que cero")
            nuevo_precio = -1

        if not validar_precio(nuevo_precio):
            print("El precio debe ser un número entero mayor que cero")
        elif actualizar_precio(bodega, codigo, nuevo_precio):
            print("Precio actualizado")
        else:
            print("El código no existe")

        respuesta_valida = False
        while not respuesta_valida:
            continuar = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
            if continuar in ("s", "n"):
                respuesta_valida = True
            else:
                print("Ingrese 's' o 'n'.")


def manejar_opcion_4(herramientas, bodega):
    codigo = input("Ingrese código de la herramienta: ").strip().upper()
    nombre = input("Ingrese nombre: ")
    categoria = input("Ingrese categoría: ")
    subcategoria = input("Ingrese subcategoría: ")
    marca = input("Ingrese marca: ")
    pais_origen = input("Ingrese país de origen: ")
    es_electrica_entrada = input("¿Es eléctrica? (s/n): ").strip().lower()

    try:
        precio = int(input("Ingrese precio: ").strip())
        unidades = int(input("Ingrese unidades: ").strip())
    except ValueError:
        print("Debe ingresar valores enteros para precio y unidades.")
        return

    controles = [
        ("código", validar_codigo(codigo)),
        ("nombre", validar_nombre(nombre)),
        ("categoría", validar_categoria(categoria)),
        ("subcategoría", validar_subcategoria(subcategoria)),
        ("marca", validar_marca(marca)),
        ("país de origen", validar_pais_origen(pais_origen)),
        ("es_electrica", validar_es_electrica(es_electrica_entrada)),
        ("precio", validar_precio(precio)),
        ("unidades", validar_unidades(unidades)),
    ]

    valido = True
    for campo, es_valido in controles:
        if valido and not es_valido:
            print(f"Valor inválido para {campo}.")
            valido = False

    if valido:
        if agregar_herramienta(
            herramientas,
            bodega,
            codigo,
            nombre,
            categoria,
            subcategoria,
            marca,
            pais_origen,
            es_electrica_entrada,
            precio,
            unidades,
        ):
            print("Herramienta agregada")
        else:
            print("El código ya existe")


def main():
    herramientas = {
        "H001": ["Taladro Percutor", "electrica", "taladro", "Bosch", "Alemania", True],
        "H002": ["Martillo Carpintero", "manual", "martillo", "Stanley", "USA", False],
        "H003": ["Sierra Circular", "electrica", "sierra", "DeWalt", "USA", True],
        "H004": ["Nivel Laser", "medicion", "nivel", "Leica", "Suiza", True],
        "H005": ["Juego Llaves", "manual", "llave", "Tramontina", "Brasil", False],
        "H006": ["Lijadora Orbital", "electrica", "lijadora", "Makita", "Japon", True],
    }

    bodega = {
        "H001": [89990, 8],
        "H002": [12990, 15],
        "H003": [149990, 3],
        "H004": [199990, 0],
        "H005": [34990, 6],
        "H006": [79990, 4],
    }

    opcion = 0
    while opcion != 6:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            categoria = input("Ingrese categoría a consultar: ")
            unidades_categoria(herramientas, bodega, categoria)
        elif opcion == 2:
            p_min, p_max = solicitar_rango_precios()
            busqueda_precio(herramientas, bodega, p_min, p_max)
        elif opcion == 3:
            manejar_opcion_3(bodega)
        elif opcion == 4:
            manejar_opcion_4(herramientas, bodega)
        elif opcion == 5:
            codigo = input("Ingrese código de la herramienta a eliminar: ")
            if eliminar_herramienta(herramientas, bodega, codigo):
                print("Herramienta eliminada")
            else:
                print("El código no existe")
        elif opcion == 6:
            print("Programa finalizado.")


if __name__ == "__main__":
    main()
