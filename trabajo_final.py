sesiones = [
    ["Cliente1", 210, 12],
    ["Cliente2", 45, 5],
    ["Cliente3", 120, 6],
    ["Cliente4", 190, 2],
    ["Cliente5", 300, 9]
]

def clasificacion_compromisos(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

print("informe completo de los compromisos de los clientes")
print("-" * 35)

for fila in sesiones:
    id_clientes = fila[0]
    duracion = fila[1]
    clics = fila[2]
    
    clasificacion = clasificacion_compromisos(duracion, clics)
    print(f": {id_clientes} | Compromiso: {clasificacion}")
