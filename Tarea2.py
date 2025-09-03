""" 
1- Calcula el promedio de notas de cada estudiante y determina quién tiene el promedio más alto y más bajo. 
2- Cuenta cuántos estudiantes aprobaron todas sus asignaturas (todas las notas >= 4.0). 
3-¿Cuál es la nota más frecuente (moda) considerando todas las notas de todos los estudiantes?
4-¿Qué porcentaje de estudiantes tiene al menos una nota bajo 4.0?
5- Entrega un listado ordenado (de mayor a menor) de los estudiantes según su promedio. 
"""

# Primero, se valida la importación de las librerías necesarias
try:
    import pandas as pd
except ImportError:
    print("Pandas no está instalado. Por favor, instala pandas para ejecutar este código.")
    exit()
try:
    import numpy as np
except ImportError:
    print("NumPy no está instalado. Por favor, instala numpy para ejecutar este código.")
    exit()

estudiantes = [
    {"nombre": "Ana", "notas": [6.5, 7.0, 5.8]},
    {"nombre": "Luis", "notas": [4.2, 5.1, 6.0]},
    {"nombre": "Sofía", "notas": [3.9, 4.0, 4.5]},
    {"nombre": "Pedro", "notas": [5.5, 6.1, 5.9]},
    {"nombre": "Valentina", "notas": [7.0, 6.8, 6.9]},
    {"nombre": "Javier", "notas": [4.0, 4.2, 4.1]},
    {"nombre": "Camila", "notas": [5.0, 5.5, 5.8]},
    {"nombre": "Martín", "notas": [3.5, 4.0, 4.2]},
    {"nombre": "Fernanda", "notas": [6.2, 6.5, 6.0]},
    {"nombre": "Tomás", "notas": [4.8, 5.0, 5.2]},
    {"nombre": "Josefa", "notas": [5.9, 6.0, 6.1]},
    {"nombre": "Matías", "notas": [3.8, 4.1, 4.0]},
    {"nombre": "Ignacio", "notas": [6.7, 6.9, 7.0]},
    {"nombre": "Daniela", "notas": [5.2, 5.4, 5.6]},
    {"nombre": "Sebastián", "notas": [4.3, 4.5, 4.7]}
]

#            !Pregunta 1
"""
? 1- Calcula el promedio de notas de cada estudiante y determina quién tiene el promedio más alto y más bajo. 
"""

print("\n--- Pregunta 1: Promedio de notas y extremos ---")

try:
    # Convertir el diccionario en dataframe con pandas.
    df_estudiantes = pd.DataFrame(estudiantes)

    # Calcular el promedio usando numpy y redondear con numpy también
    df_estudiantes['promedio'] = df_estudiantes['notas'].apply(lambda notas: np.round(np.mean(notas), 1))

    # Mostrar el dataframe tomando solo el nombre y el promedio.
    print("Listado de estudiantes con promedios: ")
    print(df_estudiantes[['nombre','promedio']])

    # Calcular el promedio más alto y más bajo usando numpy
    promedios_array = df_estudiantes['promedio'].to_numpy()
    promedio_mas_alto = np.max(promedios_array)
    promedio_mas_bajo = np.min(promedios_array)

    # Obtener los estudiantes con el promedio más alto y más bajo usando pandas
    estudiante_promedio_alto = df_estudiantes[df_estudiantes['promedio'] == promedio_mas_alto]['nombre'].values[0]
    estudiante_promedio_bajo = df_estudiantes[df_estudiantes['promedio'] == promedio_mas_bajo]['nombre'].values[0]

    print(f"El estudiante con el promedio más alto es {estudiante_promedio_alto} con un promedio de {promedio_mas_alto}")
    print(f"El estudiante con el promedio más bajo es {estudiante_promedio_bajo} con un promedio de {promedio_mas_bajo}")
except Exception as e:
    print("Error en Pregunta 1:", e)


#            !Pregunta 2
"""
2- Cuenta cuántos estudiantes aprobaron todas sus asignaturas (todas las notas >= 4.0).
"""

print("\n--- Pregunta 2: Estudiantes que aprobaron todas sus asignaturas ---")

try:
    # Usar numpy para convertir las listas de notas en arrays y verificar condición
    aprobados_bool = df_estudiantes['notas'].apply(lambda notas: np.all(np.array(notas) >= 4.0))

    # Filtrar con pandas
    estudiantes_aprobados = df_estudiantes[aprobados_bool]

    # Contar con pandas
    cantidad_estudiantes_aprobados = estudiantes_aprobados.shape[0]

    print(f"Cantidad de estudiantes que aprobaron todas sus asignaturas: {cantidad_estudiantes_aprobados}")
except Exception as e:
    print("Error en Pregunta 2:", e)


#            !Pregunta 3
"""
3-¿Cuál es la nota más frecuente (moda) considerando todas las notas de todos los estudiantes?
"""

print("\n--- Pregunta 3: Nota más frecuente (moda) ---")

try:
    # Obtener todas las listas de notas en una sola lista usando numpy.concatenate
    listas_de_notas = df_estudiantes['notas'].tolist()
    todas_las_notas = np.concatenate([np.array(notas) for notas in listas_de_notas])

    # Calcular la moda usando pandas
    moda_serie = pd.Series(todas_las_notas).mode()
    moda_nota = moda_serie.iloc[0] if not moda_serie.empty else None

    if moda_nota is not None:
        print(f"La nota más frecuente (moda) considerando todas las notas de todos los estudiantes es: {moda_nota}")
    else:
        print("No hay notas válidas para calcular la moda.")
except Exception as e:
    print("Error en Pregunta 3:", e)


#            !Pregunta 4
"""
4-¿Qué porcentaje de estudiantes tiene al menos una nota bajo 4.0?
"""

print("\n--- Pregunta 4: Porcentaje de estudiantes con al menos una nota bajo 4.0 ---")

try:
    # Usar numpy para verificar si alguna nota es menor a 4.0
    tiene_nota_baja_bool = df_estudiantes['notas'].apply(lambda notas: np.any(np.array(notas) < 4.0))

    # Filtrar con pandas
    estudiantes_con_nota_baja = df_estudiantes[tiene_nota_baja_bool]

    # Calcular porcentaje usando numpy
    cantidad_estudiantes_con_nota_baja = estudiantes_con_nota_baja.shape[0]
    total_estudiantes = df_estudiantes.shape[0]
    porcentaje_estudiantes_con_nota_baja = np.round((cantidad_estudiantes_con_nota_baja / total_estudiantes) * 100, 2) if total_estudiantes > 0 else 0

    print(f"El porcentaje de estudiantes que tiene al menos una nota bajo 4.0 es: {porcentaje_estudiantes_con_nota_baja:.2f}%")
except Exception as e:
    print("Error en Pregunta 4:", e)


#            !Pregunta 5
"""
5- Entrega un listado ordenado (de mayor a menor) de los estudiantes según su promedio. 
"""

print("\n--- Pregunta 5: Listado ordenado de estudiantes según su promedio ---")

try:
    # Ordenar usando pandas
    df_estudiantes_ordenado = df_estudiantes.sort_values(by='promedio', ascending=False)

    # Seleccionar columnas usando pandas
    listado_ordenado = df_estudiantes_ordenado[['nombre', 'promedio']]

    # Mostrar el listado
    print("Listado ordenado de estudiantes según su promedio (de mayor a menor):")
    print(listado_ordenado)
except Exception as e:
    print("Error en Pregunta 5:", e)