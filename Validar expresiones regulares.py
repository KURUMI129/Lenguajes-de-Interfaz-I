import re

# 1. Definimos los patrones (las reglas) para cada dato
patron_nombre = r"^[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+(?:\s[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+)*$"
patron_telefono = r"^\d{10}$"
patron_correo = r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"
patron_rfc = r"^[A-ZÑ&]{3,4}\d{6}[A-Z0-9]{3}$"
patron_curp = r"^[A-Z]{4}\d{6}[HM][A-Z]{5}[A-Z0-9]\d$"

# 2. Función sencilla para validar e imprimir el resultado
def validar(etiqueta, patron, texto):
    if re.match(patron, texto):
        print(f"✅ {etiqueta}: CORRECTO")
    else:
        print(f"❌ {etiqueta}: INCORRECTO")
    print("-" * 30)

# 3. Interacción directa con el usuario
print("=== SISTEMA DE VALIDACIÓN DE DATOS ===")

nombre = input("Ingresa el Nombre (Iniciando con mayúsculas): ")
validar("Nombre", patron_nombre, nombre)

telefono = input("Ingresa el Teléfono (10 dígitos exactos): ")
validar("Teléfono", patron_telefono, telefono)

correo = input("Ingresa el Correo Electrónico: ")
validar("Correo", patron_correo, correo)

rfc = input("Ingresa el RFC: ")
validar("RFC", patron_rfc, rfc)

curp = input("Ingresa la CURP: ")
validar("CURP", patron_curp, curp)