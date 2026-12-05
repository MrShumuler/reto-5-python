#213022_917


def evaluar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"



sesiones = [
    ["Cliente_01", 210, 10],
    ["Cliente_02", 40, 6],
    ["Cliente_03", 130, 5],
    ["Cliente_04", 250, 2],
    ["Cliente_05", 195, 11],
    ["Cliente_06", 95, 4]
]


print("--- INFORME DE COMPROMISO DE CLIENTES ---")
for fila in sesiones:
    id_cliente = fila[0]
    tiempo = fila[1]
    cantidad_clics = fila[2]

    resultado = evaluar_compromiso(tiempo, cantidad_clics)
    print("ID Cliente:", id_cliente, "| Compromiso:", resultado)