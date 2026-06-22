#funcion de menu
def menu():
    print("""
========== MENÚ PRINCIPAL ==========
1. Agregar estudiante
2. Buscar estudiante
3. Eliminar estudiante
4. Actualizar estados
5. Mostrar estudiantes
6. Salir
=====================================
""")
    
#funcion de opciones
def leer_opciones():
    try:
        opcion=int(input("Ingresa una opción del 1 al 6: \n"))
        if opcion >= 1 and opcion <=6:
            return opcion
        else:
            print("ERROR, debe ser una opción valida.")
            return 0
    except ValueError:
        print("ERROR, debe ser solo número entero.")

#funciones de validacion
def validar_nombre(nombre):
    if nombre.strip() !="":
        return True
    else:
        return False

def validar_edad(edad):
    if edad > 0:
        return True
    else:
        return False
    
def validar_nota(nota):
    if nota >=1.0 and nota <= 7.0:
        return True
    else:
        return False
    
#funcion agregar estudiante.
def agregar_estudiante(lista_estudiante):
    print("======================")
    print()
    print("===Agregar estudiante===")
    nombre=input("Ingresa el nombre del estudiante:\n")
    if not validar_nombre(nombre):
        print("ERROR, el nombre no puede estar vacío.")
        return
    
    try:
        edad=int(input("Ingresa la edad del estudiante:\n"))
        if not validar_edad(edad):
            print("ERROR, la edad debe ser mayor a 0.")
            return
    except ValueError:
        print("Solo debe ser un numero entero positivo.")
        return
    
    try:
        nota=float(input("Ingresa la nota a registrar:\n"))
        if not validar_nota(nota):
            print("ERROR, la nota debe ser entre el 1.0 y el 7.0")
            return
    except ValueError:
        print("Debe ser solo números, no letras ni símbolos ni espacios.")
        return
    

    estudiante={"nombre": nombre.strip(),
                "edad": edad,
                "nota": nota,
                "aprobado": False}
    
    lista_estudiante.append(estudiante)
    print("Estudiante agregado correctamente.")

#funcion de busqueda de estudiante.
def buscar_estudiante(lista_estudiante,estudiante_buscado):
    estudiante_buscado=estudiante_buscado.strip().lower()
    for i in range(len(lista_estudiante)):
        estudiante_actual=lista_estudiante[i]["nombre"].strip().lower()
        if estudiante_actual==estudiante_buscado:
            return i
    return -1

#funcion muestra de datos
def mostrar_datos_estudiantes(estudiante):
    print()
    print("********************************")
    print("nombre:", estudiante["nombre"])
    print("edad:", estudiante["edad"])
    print("nota:",estudiante["nota"])
    if estudiante["aprobado"]==True:
        print("Estudiante: Aprobado.")
    else:
        print("Estudiante: No Aprobado.")

#funcion de eliminar estudiante
def eliminar_estudiante(lista_estudiante):
    print("========================")
    print()
    print("===Eliminación de estudiante en la base de datos===")
    nombre=input("Ingresa el nombre del estudiante que desea eliminar:\n")
    posicion=buscar_estudiante(lista_estudiante,nombre)
    if posicion !=-1:
        lista_estudiante.pop(posicion)
        print("Estudiante eliminado de la base de datos correctamente.")
    else:
        print(f"El estudiante {nombre} no se encuentra registrado.")

#actualizar estado.
def actualizar_aprobados(lista_estudiante):
    for estudiante in lista_estudiante:
        if estudiante["nota"]>=4.0:
            estudiante["aprobado"]=True
        else:
            estudiante["aprobado"]=False

#mostrar estudiante.
def mostrar_estudiante(lista_estudiante):
    print()
    print()
    print("=== LISTA DE ESTUDIANTES ===")
    actualizar_aprobados(lista_estudiante)
    if len(lista_estudiante)==0:
        print("no hay estudiante registrado.")
        return
    for estudiante in lista_estudiante:
        mostrar_datos_estudiantes(estudiante)
        print("********************************************")

#programa final
estudiantes=[]
while True:
    menu()
    opciones=leer_opciones()
    if opciones==1:
        agregar_estudiante(estudiantes)
    elif opciones==2:
        print("===Buscar estudiante===")
        nombre=input("Ingresa el nombre del estudiante a buscar:\n")
        posicion=buscar_estudiante(estudiantes,nombre)
        if posicion !=-1:
            print("Estudiante encontrado en la posición", posicion)
            actualizar_aprobados(estudiantes)
            mostrar_datos_estudiantes(estudiantes[posicion])
        else:
            print("Estudiante no encontrado.")
    elif opciones==3:
        eliminar_estudiante(estudiantes)
    elif opciones==4:
        actualizar_aprobados(estudiantes)
        print("Actualización de estado... actualizada.")
    elif opciones==5:
        mostrar_estudiante(estudiantes)
    elif opciones==6:
        print("Gracias por usar el sistema. Vuelva Pronto")
        break
    else:
        print("Intenta nuevamente.")
