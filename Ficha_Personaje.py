# Ficha de personaje - Ejercicio Evaluable 2
# Autor: Damián Carrillo Arjones
# Este programa muestra la ficha de un personaje ficticio utilizando variables, asignaciones múltiples y desempaquetado.

# ----- VARIABLES GLOBALES -----
nombre_personaje = "Aldren Stormblade"   # tipo str (cadena)
nivel = 12                               # tipo int (entero)
salud = 87.5                             # tipo float (decimal)
es_heroe = True                          # tipo bool (booleano)

# Asignación múltiple de atributos principales
fuerza, agilidad, magia = 15, 12, 8      # asignación múltiple en una sola línea

# Desempaquetado de una tupla con datos adicionales
clase, raza, reino = ("Guerrero", "Elfo", "Eldoria")

# ----- FUNCIÓN CON VARIABLE LOCAL -----
def mostrar_ficha():
    # Variable local (solo existe dentro de esta función)
    arma_principal = "Espada del Alba"
    
    # Comentario: aquí mostramos todos los datos del personaje usando f-strings
    print("===================================")
    print(f"       FICHA DE PERSONAJE   ")
    print("===================================\n")
    print(f"Nombre: {nombre_personaje}")
    print(f"Raza: {raza}")
    print(f"Clase: {clase}")
    print(f"Reino: {reino}")
    print(f"Nivel: {nivel}")
    print(f"Salud: {salud}")
    print(f"Fuerza: {fuerza}")
    print(f"Agilidad: {agilidad}")
    print(f"Magia: {magia}")
    print(f"Arma principal: {arma_principal}")
    print(f"¿Es un héroe?: {es_heroe}")
    print("\n===================================")
    print("¡Listo para la aventura!")
    print("===================================")

# Comentario: llamamos a la función para mostrar la ficha en pantalla
mostrar_ficha()
