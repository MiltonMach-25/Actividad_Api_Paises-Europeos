# API DE PAISES EUROPEOS - JUEGO DE BÚSQUEDA

import requests
import random

# Búsqueda binaria
def busqueda_binaria(lista, objetivo):
    izquierda, derecha = 0, len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        valor_medio = lista[medio]
        if valor_medio == objetivo:
            return medio
        elif valor_medio < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1

# Búsqueda lineal
def busqueda_lineal(lista, objetivo):
    for i in range(len(lista)):
        if lista[i] == objetivo:
            return i
    return -1

# Cargar países desde la API
def cargar_paises(idioma, orden):
    url = "https://restcountries.com/v3.1/region/europe"
    response = requests.get(url)
    data = response.json()

    paises = []
    pais_info = {}

    for country in data:
        if idioma == "1":  # inglés
            nombre = country["name"]["common"]
        else:  # español si existe traducción
            nombre = country["translations"].get("spa", {}).get("common", country["name"]["common"])
        paises.append(nombre)
        pais_info[nombre] = country

    if orden == "1":  # ordenados
        paises.sort()
    else:  # aleatorios
        random.shuffle(paises)

    return paises, pais_info

# Buscar país en la lista
def buscar_pais(paises, pais_info):
    print("\nTipo de búsqueda:")
    print("1. Lineal")
    print("2. Binaria")
    tipo_busqueda = input("Opción: ")

    buscado = input("Ingrese el nombre del país a buscar: ")

    if tipo_busqueda == "1":
        indice = busqueda_lineal(paises, buscado)
    elif tipo_busqueda == "2":
        indice = busqueda_binaria(paises, buscado)
    else:
        print("Opción no válida.")
        return

    if indice != -1:
        pais = paises[indice]
        maps_url = pais_info[pais]["maps"]["googleMaps"]
        print(f"\nNombre: {pais}")
        print(f"Google Maps: {maps_url}")
    else:
        print(f"\nEl país '{buscado}' no se encuentra en la lista.")

# Mostrar todos los países
def mostrar_todos(paises):
    print("\nLista de países:")
    for p in paises:
        print(p)

# Menú principal
def menu():
    print("\n=== PROGRAMA DE PAISES EUROPEOS ===")

    print("\nElige idioma:")
    print("1. Inglés")
    print("2. Español")
    idioma = input("Opción: ")

    print("\nElige orden de la lista:")
    print("1. Ordenado")
    print("2. Aleatorio")
    orden = input("Opción: ")

    paises, pais_info = cargar_paises(idioma, orden)

    while True:
        print("\nMENÚ PRINCIPAL")
        print("1. Buscar país")
        print("2. Mostrar todos los países")
        print("3. Salir")
        opcion = input("Seleccione: ")

        if opcion == "1":
            buscar_pais(paises, pais_info)
        elif opcion == "2":
            mostrar_todos(paises)
        elif opcion == "3":
            print("Hasta pronto.")
            break
        else:
            print("Opción inválida.")

# Iniciar programa
menu()
