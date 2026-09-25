from Dominio import *

""" 1. Estudiante tiene promedio si:
        1. es un estudiante
        2. esta inscrito a una materia   
        3. esa materia tiene calificacion """

def prom_estudiante(x): 
    if x in estudiante and x in materia and x in calificacion:
        return True
    return False

""" 2. Un estudiante tiene clases si:
        1. es un estudiante
        2. esta inscrito en la materia
        3. existe un profesor que imparte esa misma materia con un salon asignado """

def tiene_clase (x):
    if x in estudiante and x in materia: 
        materias_alumno = materia[x]

        for prof, info in estar.items():
            if info['materia'] in materias_alumno:
                return True
    return False

""" 3. El estudiante se puede sentar si: 
        1. tiene una silla asignada
        2. es estudiante """

def sentar_silla(x):
    if x in estudiante and x in silla:
        return True
    return False

""" 4. Un salon esta limpio si:
        1. tiene un bote de basura """

def salon_limpio(x):
    if x in salon and x in tiene_bote:
        return True
    return False

""" 5. una materia esta asignada a un estudiante si: 
        1. el alumno esta en la clase
        2. esta en el horario """

def materia_asignada(x):
    if x in horario:
        for alumno, lista_materias in materia.items():
            if x in lista_materias:
                return True
    return False


print("¿Carlos tiene promedio?:", prom_estudiante('carlos'))
print("¿Marcos tiene promedio?:", prom_estudiante('marcos'))

print("¿Carlos tiene clase?:", tiene_clase('carlos'))
print("¿Juancho tiene clase?:", tiene_clase('juancho'))

print("¿Carlos se puede sentar?:", sentar_silla('carlos'))
print("¿Marcos se puede sentar?:", sentar_silla('marcos'))

print("¿Calculo esta asignada?:", materia_asignada('calculo'))      
print("¿Programacion esta asignada?:", materia_asignada('programacion'))



