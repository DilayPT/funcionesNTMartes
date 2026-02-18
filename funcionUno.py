#funcion para ccrear una lista de diccionarios
def crear_lista_diccionarios(cantidadEstudiantes):
    estudiandes= []
    for _ in range(cantidadEstudiantes):
        estudiante = {}
        estudiante["id"]=input("id:")
        estudiante["documento"]=input("documento:")
        estudiante["esBecado"]=input("esBecado:")
        estudiante["nombres"]=input("nombres:")
        estudiandes.append(estudiante)
    return estudiandes

def crear_lista_diccionarios(cantidadEstudiantes):
    return [
        {
            "id": input("id:"),
            "documento": input("documento:"),
            "esBecado": input("esBecado:"),
            "nombres": input("nombres:")
        }
        for _ in range(cantidadEstudiantes)
    ]