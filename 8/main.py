import pandas as pd

# Extract

datos_alumnos = {
    "id_alumno": [1, 2, 3, 4, 5],
    "nombre": ["Daniel", "Kelpie", "Yamile", "Alejandro", "Carlos"],
    "carrera": ["Ingeniería", "Ingenieria", "Arquitectura", "Ingeniería", "Medicina"]
}

# Datos de calificaciones
datos_calificaciones = {
    "id_alumno": [1, 1, 2, 2, 3, 3, 4, 4, 5, 5],
    "materia": [
        "Matemáticas", "Programación",
        "Programación", "Matemáticas",
        "Construcciones", "Dibujo",
        "Matemáticas", "Programación",
        "Biología", "Anatomia"
    ],
    "calificacion": [85, 92, None, 78, 95, 88, 70, None, 60, 73]
}

df_alumnos = pd.DataFrame(datos_alumnos)
df_calificaciones = pd.DataFrame(datos_calificaciones)

print("\nAlumnos:")
print(df_alumnos)
print("\nCalificaciones:")
print(df_calificaciones)

# Transform 

# Eliminar filas con calificaciones nulas
df_cal_limpio = df_calificaciones.dropna()

# Unir con la tabla de alumnos
df_final = pd.merge(df_cal_limpio, df_alumnos, on="id_alumno", how="left")

# Agregar columna de estado
df_final["estatus"] = df_final["calificacion"].apply(
    lambda x: "Aprobado" if x >= 70 else "Reprobado"
)

print("\n=== DATOS TRANSFORMADOS ===")
print(df_final)

# Load

# Guardar el resultado en un archivo CSV
archivo_salida = "calificaciones_procesadas.csv"
df_final.to_csv(archivo_salida, index=False)
print(f"\nDatos cargados exitosamente en: {archivo_salida}")
