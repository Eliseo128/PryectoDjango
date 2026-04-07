from django.db import models

# Modelo para representar un Empleado en la base de datos
class Empleado(models.Model):
    # Campo de texto para el nombre (máximo 200 caracteres)
    nombre = models.CharField(max_length=200)
    # Campo de texto para el ID del empleado
    id_empleado = models.CharField(max_length=200)
    # Campo de texto para el teléfono (máximo 10 caracteres)
    telefono = models.CharField(max_length=10)
    # Campo de texto para la dirección
    direccion = models.CharField(max_length=150)
    # Campo booleano (verdadero/falso) para saber si trabaja actualmente
    trabaja = models.BooleanField(default=True)
    # Campo de texto para el departamento
    departamento = models.CharField(max_length=200)
    
    # Método mágico que define cómo se muestra el objeto al imprimirlo (en este caso el nombre)
    def __str__(self):
        return self.nombre
