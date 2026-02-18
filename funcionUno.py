#Funcion para-- crear una lista de diccionarios 

def crear_lista_de_diccionario(cantidadEstudiantes):
    estudiantes=[]
    for _ in range(cantidadEstudiantes):
        estudiantes={}
        estudiante["id"]:input("id: ")
        estudiante["documento"]:input("documento: ")
        estudiante["esBecado"]:input("esBecado?:")
        estudiante["nombres"]:input("nombres: ")
        estudiantes.append(estudiante)
    return estudiantes    
        
    