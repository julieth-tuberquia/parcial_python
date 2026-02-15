# algoritmo 1: Lista de 5 gestores 
gestores = [
    {"nombre": "Ana López", "correo": "ana@nafnaf.com", "password": "1234", "empresa": "nafnaf"},
    {"nombre": "Carlos Ruiz", "correo": "carlos@rifle.com", "password": "5678", "empresa": "rifle"},
    {"nombre": "María Gómez", "correo": "maria@aeo.com", "password": "abcd", "empresa": "aeo"},
    {"nombre": "Juan Pérez", "correo": "juan@aeo", "password": "wxyz", "empresa": "aeo"},
    {"nombre": "Laura Torres", "correo": "laura@chevi", "password": "9999", "empresa": "chevi"}
]

print("Gestores disponibles:")
for gestor in gestores:
    print(f"- {gestor['correo']} / {gestor['password']}")

# algoritmo  2: LOGIN 

correoBD = "ana@nafnaf.com"  # usuario por defecto
contraseñaBD = "1234"

intentosPermitidos = 3
contadorIntentos = 0

while contadorIntentos < intentosPermitidos:
    correoDigitado = input("\nDigita tu correo: ")
    contraseñaDigitada = input("Digita tu contraseña: ")
    
    if correoDigitado == correoBD and contraseñaDigitada == contraseñaBD:
        print("😁 Login OK")
        break
    else:
        print(f"🙅‍♀️ Fallaste. Te quedan {intentosPermitidos - contadorIntentos - 1} intentos")
        contadorIntentos += 1

if contadorIntentos == intentosPermitidos:
    print("⛔ Acceso bloqueado")
    exit()

print("¡Bienvenido al sistema Medellín Recicla!♻🗑")


# algoritmo  3: Registrar recolecciones (20 por material)

recolecciones = {
    "PET": [],
    "CARTON": [],
    "VIDRIO": [],
    "METAL": []
}

materiales = ["PET", "CARTON", "VIDRIO", "METAL"]

for material in materiales:
    print(f"\n--- {material} ---")
    for i in range(20):
        valor = float(input(f"Medición {i+1} ({material}): "))
        recolecciones[material].append(valor)

print("\n Todas las recolecciones registradas!😉")


# algoritmo  4: Calcular promedios 
def calcular_promedio(lista):
    numeroElementos = len(lista)
    suma = 0
    for elemento in lista:
        suma += elemento
    return suma / numeroElementos

# Promedios por material
promedioPET = calcular_promedio(recolecciones["PET"])
promedioCARTON = calcular_promedio(recolecciones["CARTON"])
promedioVIDRIO = calcular_promedio(recolecciones["VIDRIO"])
promedioMETAL = calcular_promedio(recolecciones["METAL"])

# Promedio global
todasMediciones = recolecciones["PET"] + recolecciones["CARTON"] + recolecciones["VIDRIO"] + recolecciones["METAL"]
promedioGlobal = calcular_promedio(todasMediciones)

print("\n--- PROMEDIOS 📊 ---")
print(f"PET: {promedioPET:.2f} kg")
print(f"CARTON: {promedioCARTON:.2f} kg")
print(f"VIDRIO: {promedioVIDRIO:.2f} kg")
print(f"METAL: {promedioMETAL:.2f} kg")
print(f"GLOBAL: {promedioGlobal:.2f} kg")

# ALGORITMO 5: Clasificación 
def clasificar_material(promedio):
    if promedio < 8:
        return "Bajo (hay que mejorar cultura )"
    elif promedio >= 8 and promedio <= 15:
        return "Estable"
    else:
        return "Alto (excelente)"

def clasificar_global(promedio):
    if promedio < 10:
        return "Alerta"
    elif promedio >= 10 and promedio < 15:
        return "Operación normal"
    else:
        return "Jornada sobresaliente"

print("\n--- CLASIFICACIÓN ---")
print(f"PET: {clasificar_material(promedioPET)}")
print(f"CARTON: {clasificar_material(promedioCARTON)}")
print(f"VIDRIO: {clasificar_material(promedioVIDRIO)}")
print(f"METAL: {clasificar_material(promedioMETAL)}")
print(f"GLOBAL: {clasificar_global(promedioGlobal)}")

print("\n COMPLETADO !👌")