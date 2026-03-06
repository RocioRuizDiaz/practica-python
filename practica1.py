import sqlite3

# crear base de datos
conexion = sqlite3.connect('empresa.db')
cursor = conexion.cursor()

# crear tabla
cursor.execute("""
CREATE TABLE IF NOT EXISTS empleados (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT,
    horas_trabajadas INTEGER,
    valor_hora REAL
)
""")

conexion.commit()



# consultar empleados
cursor.execute("SELECT * FROM empleados WHERE nombre = 'Juan'")
resultado = cursor.fetchone()

if resultado is None:
    cursor.execute("""
    INSERT INTO empleados(nombre, horas_trabajadas, valor_hora)
    VALUES('Juan', 40, 2000)
    """)
    conexion.commit()
else:
    id, nombre, horas, valor = resultado
    sueldo = horas * valor
    print(f"{nombre} trabajo {horas} hs. Su sueldo semanal es ${sueldo}")    
# cálculo de horas
lunes = 8
martes = 8
miercoles = 8
jueves = 8
viernes = 6

horas_totales = lunes + martes + miercoles + jueves + viernes
horas_extra = max(0, horas_totales - 40)

print("Horas totales:", horas_totales)
print("Horas extra:", horas_extra)

conexion.close()

def saludar(nombre):
    return f", {nombre}"

def despedir(nombre):
    return f"Chau, {nombre}!"