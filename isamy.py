def menu():
    print("Menu del sistema")
    print("1. Agregar tarea.")
    print("2. Buscar tarea.")
    print("3. Eliminar Tarea.")
    print("4. Actualizar tarea.")
    print("5. Mostrar tarea.")
    print("6. Salir.")
def opciones():
    op = int(input("ingrese una opcion del 1 al 6:"))
    if op not in [1,2,3,4,5,6]:
        print("ingrese una opcion valida del 1 al 6")
        return 0
    else:
        return op
def registrar(lista_completa):
    tarea = input("Agregue una tarea:")
    if tarea.strip()== "":
        print("Error debe ingresar un nombre con almenos 1 caracter.")
        return
    try:
        prioridad = int(input("Ingrese la prioridad de la tarea:"))
        if prioridad not in [1,2,3,4,5,6,7,8,9,10]:
            print("la prioridad debe estar entre 1 y 10")
            return
        tiempo = float(input("Ingrese el tiempo de la tarea:"))
        if tiempo < 0:
            print("Error el tiempo debe de ser mayor a cero")
            return
    except ValueError:
        print("ingrese un numero valido para continuar")
        return
    lista = {"tarea": tarea,
             "prioridad": prioridad,
             "tiempo": tiempo,
             "estado": False}
    lista_completa.append(lista)
    print("Registro exitoso")
def buscar(lista_completa, nombre_tarea):
    for i in range (len(lista_completa)):
        if lista_completa [i] ["tarea"] == nombre_tarea:
            return i
        return -1
def actualizar(lista_completa):
    for lista in lista_completa:
        if lista ["prioridad"] >= 5:
            lista ["estado"] = True
        else:
            lista ["estado"] = False
def mostrar(lista_completa):
    actualizar(lista_completa)
    print("Reporte de tareas")
    if len(lista_completa) == 0:
        print("no hay regitro de tareas")
        return
    for lista in lista_completa:
        print("=== LISTA DE TAREAS ===")
        print (f"tarea: {lista["tarea"]}")
        print (f"prioridad: {lista["prioridad"]}")
        print (f"tiempo: {lista["tiempo"]}")
        if lista ["estado"] == True:
            print ("Estado: COMPLETADA")
        else:
            print ("Estado: PENDIENTE")
        print("*********************************")
        
lista_tareas = []

while True:
    menu()
    opc = opciones()
    if opc == 1:
        registrar(lista_tareas)
    elif opc == 2:
        tarea = input("ingrese la tarea que desea buscar:")
        pos = buscar(lista_tareas, tarea)
        if pos != -1:
            lista = lista_tareas[pos]
            print ("Busqueda de tareas")
            print("=== LISTA DE TAREAS ===")
            print (f"tarea: {lista["tarea"]}")
            print (f"prioridad: {lista["prioridad"]}")
            print (f"tiempo: {lista["tiempo"]}")
            print(f"Estado: {lista["estado"]}")
        else:
            print("no existe")
    elif opc == 3:
        nombre = input("ingrese la tarea que desea eliminar")
        pos = buscar(lista_tareas, tarea)
        if pos != -1:
            lista_tareas.pop(pos)
            print ("eliminado con exito")
    elif opc == 4:
        actualizar(lista_tareas)
        print ("se actualizo")
    elif opc == 5:
        mostrar(lista_tareas)
        print ("******************************")
    elif opc == 6:
        print("salir")
        break
    
