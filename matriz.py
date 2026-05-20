# Michael Daniel Páez Luis
# Grupo: 213022A_2201
# Programa: Fundamentos de programación
# Codigo fuente: autoria propia
MAX_HORAS = 40 

HORAS_TRABAJO = [
    ["francisco", 9,  7,  10, 8,  6],
    ["Daniel",    8,  9,  9,  10, 9],
    ["Karina",    6,  7,  7,  6,  8],
    ["Mercedes",  10, 10, 9,  8,  10]
]

def JORNADAS_TRABAJO(registro):
    
    nombre = registro[0]
    horas_semana = registro[1:]

    horas_totales = 0
    for x in horas_semana:
        horas_totales = horas_totales + x

    if horas_totales > MAX_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return nombre, horas_totales, clasificacion

print("Control de horas y jornada laboral semananalmente")
print("*" * 50)

for HORAS in HORAS_TRABAJO:
    nombre, total, tipo_jornada = JORNADAS_TRABAJO(HORAS)

    print("Empleado:", nombre)
    print("Total de horas a la semana:", total)
    print("Clasificación de la jornada:", tipo_jornada)
print(" ")

print("*" * 50)
print("FIN DEL PROGRAMA")
print("*" * 50)