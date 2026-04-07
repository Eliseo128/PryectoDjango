from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Empleado

# Vista para mostrar la lista de empleados (página de inicio)
def inicio_empleado(request):
    # Obtiene de la base de datos solo los empleados que actualmente trabajan (activos)
    empleados = Empleado.objects.filter(trabaja=True)
    # Renderiza la plantilla 'inicio.html' pasando la lista de empleados como contexto
    return render(request, 'inicio.html', {'empleados': empleados})

# Vista para agregar un nuevo empleado
def agregar_empleado(request):
    # Si la petición es POST (se envió el formulario)
    if request.method == 'POST':
        # Captura los datos enviados desde el formulario HTML
        nombre = request.POST['nombre']
        id_empleado = request.POST['id_empleado']
        telefono = request.POST['telefono']
        direccion = request.POST['direccion']
        departamento = request.POST['departamento']
        # El checkbox solo se envía si está marcado, por lo que verificamos su presencia con 'in'
        trabaja = 'trabaja' in request.POST

        # Crea un nuevo registro en la base de datos con los datos recibidos
        Empleado.objects.create(
            nombre=nombre,
            id_empleado=id_empleado,
            telefono=telefono,
            direccion=direccion,
            departamento=departamento,
            trabaja=trabaja
        )
        # Redirige a la URL que tiene el nombre 'inicio'
        return redirect('inicio')
    
    # Si la petición es GET (se accede a la página), muestra el formulario
    return render(request, 'app_empleado/agregar_empleado.html')

# Vista para borrar un empleado
def borrar_empleado(request, id_empleado):
    # Busca el empleado por su ID, o devuelve error 404 si no existe
    empleado = get_object_or_404(Empleado, id_empleado=id_empleado)
    # Elimina el registro de la base de datos
    empleado.delete()
    # Redirige a la página de inicio
    return redirect('inicio')

# Vista para mostrar la página de actualización de un empleado existente
def actualizar_empleado(request, id_empleado):
    # Busca el empleado por su ID
    empleado = get_object_or_404(Empleado, id_empleado=id_empleado)
    # Renderiza la plantilla de actualización pasando los datos actuales del empleado
    return render(request, 'app_empleado/actualizar_empleado.html', {'empleado': empleado})

# Vista que procesa los datos actualizados del empleado
def realizar_actualizacion_empleado(request, id_empleado):
    # Busca el empleado por su ID
    empleado = get_object_or_404(Empleado, id_empleado=id_empleado)
    # Si se envían nuevos datos mediante POST
    if request.method == 'POST':
        # Actualiza los atributos del objeto con los nuevos datos
        empleado.nombre = request.POST['nombre']
        empleado.telefono = request.POST['telefono']
        empleado.direccion = request.POST['direccion']
        empleado.departamento = request.POST['departamento']
        empleado.trabaja = 'trabaja' in request.POST

        # Guarda los cambios en la base de datos
        empleado.save()
        # Redirige a inicio
        return redirect('inicio')
    
    # Si se intenta acceder por GET, simplemente muestra el formulario con los datos
    return render(request, 'app_empleado/actualizar_empleado.html', {'empleado': empleado})
