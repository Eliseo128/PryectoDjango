from django.contrib import admin
from .models import Empleado

# Registramos el modelo Empleado para que se pueda ver en el panel de administrador de Django
admin.site.register(Empleado)
