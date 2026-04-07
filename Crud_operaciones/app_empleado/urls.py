from django.urls import path
from . import views

# Definimos las rutas (URLs) para nuestra aplicación 'app_empleado'
urlpatterns = [
    # Ruta de inicio, llama a la vista 'inicio_empleado'. Su nombre identificatorio es 'inicio'
    path("inicio/", views.inicio_empleado, name='inicio'),
    # Ruta para agregar empleado, llama a la vista 'agregar_empleado'
    path("agregar-empleado/", views.agregar_empleado, name='agregar_empleado'),
    # Ruta para borrar, espera un número entero que será el ID del empleado (<int:id_empleado>)
    path("borrar-empleado/<int:id_empleado>/", views.borrar_empleado, name='borrar_empleado'),
    # Ruta para mostrar el formulario de actualización de un empleado específico
    path("actualizar-empleado/<int:id_empleado>/", views.actualizar_empleado, name='actualizar_empleado'),
    # Ruta a la que se envían (POST) los datos del formulario de actualización
    path("realizar-actualizacion-empleado/<int:id_empleado>/", views.realizar_actualizacion_empleado, name='realizar_actualizacion_empleado'),
]
