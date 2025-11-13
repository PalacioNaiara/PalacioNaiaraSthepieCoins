from tareas import trabajoPractico
from mailAutomation import EmailSender

class usuario():
    def __init__(self,id,nombre,apellido,password,email,edad):
        self.id = id
        self.nombre = nombre
        self.apellido = apellido
        self.password = password
        self.email = email
        self.edad = edad

class profesor(usuario):
    def __init__(self,id,nombre,apellido,password,email,edad,especialidad):
        super().__init__(id,nombre,apellido,password,email,edad)
        self.especialidad = especialidad
        self.estudiantes= []

    def asignarTarea(self,tarea):
        for estudiante in self.estudiantes:
        email=EmailSender(self.mail, self.password)
        email.enviar_mail(destinatario=estudiante.email, 
                          asunto=tarea.descripcion,
                          mensaje=f"hola {estudiante.nombre}, se te asigno {tarea.consigna}, que tendra la siguiente consigna {tarea.consigna}")
        estudiante.tareas.append(tarea)

    def chequearEntrega(self,estudiante,tarea):
        for t in estudiante.tareas:
            if t == tarea:
                print(f"La tarea '{t.descripcion}' ha sido marcada como entregada: {t.entrega}")



    def aprobarTarea(self,estudiante,tarea):
        for t in estudiante.tareas:
            if t == tarea:
                estudiante.coins=tarea.valor
                t.aprobado=True
            print(f"El estudiante {estudiante.nombre} posee {estudiante.coins} mondedas")
        
class estudiante(usuario):
    def __init__(self,id,nombre,apellido,password,correo,edad,curso,legajo,profesor,coins=0):
        super().__init__(id,nombre,apellido,password,correo,edad)
        self.curso = curso
        self.legajo = legajo
        self.coins = coins
        self.tareas = []
        profesor.estudiantes.append(self)

    def entregarTarea(self,tarea):
        for t in self.tareas:
            if t == tarea:
                t.entrega = True

    def checkearTareas(self): #Define el método que sirve para revisar las tareas del estudiante
        if not self.tareas: #Si la lista de tareas del estudiante está vacía, osea no tiene tareas asignadas
            print(f"{self.nombre} no tiene tareas asignadas.") #muestra un mensaje avisando que no tiene ninguna tarea
        else: #Si sí tiene tareas, entonces va a else
            print(f"Tareas de {self.nombre}:") #Muestra en pantalla un título con el nombre del estudiante
            for tarea in self.tareas: #Recorre una por una todas las tareas que el estudiante tiene en su lista
                estado = "Aprobada" if tarea.aprobado else ("Entregada" if tarea.entrega else "Pendiente ") #  Esta línea decide qué texto mostrar según el estado de la tarea:
                # Si está aprobada muestra "Aprobada "
                # Si está entregada pero no aprobada muestra "Entregada "
                # Si todavía no fue entregada muestra "Pendiente "
                print(f"{tarea.descripcion}: {estado}") #Muestra en pantalla el nombre de la tarea y el estado actual si es pendiente, entregada o aprobada
 
        

