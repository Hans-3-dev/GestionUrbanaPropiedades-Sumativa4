
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages

from .models import Propiedad
from .forms import PropiedadForm


# READ: Consultar propiedades
def lista_propiedades(request):
    propiedades = Propiedad.objects.all().order_by('-fecha_registro')

    return render(request, 'propiedades/lista.html', {
        'propiedades': propiedades
    })


# CREATE: Registrar una propiedad
@staff_member_required(login_url='login')
def crear_propiedad(request):
    if request.method == 'POST':
        form = PropiedadForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Propiedad registrada correctamente.')
            return redirect('lista_propiedades')
    else:
        form = PropiedadForm()

    return render(request, 'propiedades/formulario.html', {
        'form': form,
        'titulo': 'Registrar nueva propiedad'
    })


# UPDATE: Modificar una propiedad
@staff_member_required(login_url='login')
def editar_propiedad(request, pk):
    propiedad = get_object_or_404(Propiedad, pk=pk)

    if request.method == 'POST':
        form = PropiedadForm(request.POST, instance=propiedad)

        if form.is_valid():
            form.save()
            messages.success(request, 'Propiedad actualizada correctamente.')
            return redirect('lista_propiedades')
    else:
        form = PropiedadForm(instance=propiedad)

    return render(request, 'propiedades/formulario.html', {
        'form': form,
        'titulo': 'Editar propiedad',
        'propiedad': propiedad
    })


# DELETE: Eliminar una propiedad
@staff_member_required(login_url='login')
def eliminar_propiedad(request, pk):
    propiedad = get_object_or_404(Propiedad, pk=pk)

    if request.method == 'POST':
        propiedad.delete()
        messages.success(request, 'Propiedad eliminada correctamente.')
        return redirect('lista_propiedades')

    return render(request, 'propiedades/confirmar_eliminacion.html', {
        'propiedad': propiedad
    })



# API: Consultar propiedades desde la aplicación móvil
def api_lista_propiedades(request):
    propiedades = list(
        Propiedad.objects.all()
        .order_by('-fecha_registro')
        .values(
            'id',
            'tipo',
            'direccion',
            'region',
            'comuna',
            'superficie',
            'dormitorios',
            'banos',
            'estacionamientos',
            'descripcion',
            'valor_arriendo',
            'gastos_comunes',
            'estado'
        )
    )

    return JsonResponse({'propiedades': propiedades})
