
# 1. Actualizar valores en diccionarios y listas


matriz = [[10, 15, 20], [3, 7, 14]]

cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"}
]

ciudades = {
    "México": ["Ciudad de México", "Guadalajara", "Cancún"],
    "Chile": ["Santiago", "Concepción", "Viña del Mar"]
}

coordenadas = [
    {"latitud": 8.2588997, "longitud": -84.9399704}
]

# Cambia el valor de 3 en matriz por 6
matriz[1][0] = 6

# Cambia el nombre del primer cantante a "Enrique Martin Morales"
cantantes[0]["nombre"] = "Enrique Martin Morales"

# En ciudades, cambia "Cancún" por "Monterrey"
ciudades["México"][2] = "Monterrey"

# En las coordenadas, cambia el valor de "latitud" por 9.9355431
coordenadas[0]["latitud"] = 9.9355431


#Comprobacion

print("Matriz modificada:", matriz)
print("Primer cantante modificado:", cantantes[0])
print("Lista de ciudades en México:", ciudades["México"])
print("Coordenadas modificadas:", coordenadas)

#2.- Iterar a través de una lista de diccionarios

def iterarDiccionario(lista):
    for diccionario in lista:
        # Accedemos manualmente a cada clave usando su nombre en texto
        print(f"nombre - {diccionario['nombre']}, pais - {diccionario['pais']}")

# --- Prueba del código ---
cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"},
    {"nombre": "José José", "pais": "México"},
    {"nombre": "Juan Luis Guerra", "pais": "República Dominicana"}
]

iterarDiccionario(cantantes)

#3.- Imprimir valores de una lista de diccionarios

def iterarDiccionario2(llave, lista):
    for diccionario in lista:
        # Usamos la variable 'llave' para extraer dinámicamente el valor de cada diccionario
        print(diccionario[llave])

# --- Datos de prueba ---
cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"},
    {"nombre": "José José", "pais": "México"},
    {"nombre": "Juan Luis Guerra", "pais": "República Dominicana"}
]

# --- Pruebas de ejecución ---
print("--- Valores para 'nombre' ---")
iterarDiccionario2("nombre", cantantes)

print("\n--- Valores para 'pais' ---")
iterarDiccionario2("pais", cantantes)

#4.- iterar a través de un diccionario con valores de lista

def imprimirInformacion(diccionario):
    for clave, lista in diccionario.items():
        # Impresión del encabezado: longitud en número y la clave en MAYÚSCULAS
        print(f"\n{len(lista)} {clave.upper()}")
        
        # Recorremos la lista interna para imprimir cada elemento individualmente
        for elemento in lista:
            print(elemento)

# --- Datos de prueba ---
costa_rica = {
    "ciudades": ["San José", "Limón", "Cartago", "Puntarenas"],
    "comidas": ["gallo pinto", "casado", "tamales", "chifrijo", "olla de carne"]
}

# --- Ejecución ---
imprimirInformacion(costa_rica)
