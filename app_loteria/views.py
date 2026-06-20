from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib import messages
from django.db.models import Q
from .forms import RegistrarNumeroForm, BusquedaNumeroForm
from .models import NumeroLoteria


def index(request):
    return render(request, 'index.html')


def registrar_numero(request):
    if request.method == 'POST':
        form = RegistrarNumeroForm(request.POST)
        if form.is_valid():
            numero = form.cleaned_data['number']
            # Verificar existencia (RN-01)
            if NumeroLoteria.objects.filter(number=numero).exists():
                form.add_error('number', 'El número de lotería ya existe en el sistema.')
            else:
                try:
                    obj = form.save()
                    messages.success(request, f'Número {obj.number} registrado correctamente.')
                    return redirect(reverse('app_loteria:listar_numeros'))
                except Exception:
                    form.add_error(None, 'Error al guardar el número. Intente nuevamente.')
    else:
        form = RegistrarNumeroForm()

    return render(request, 'app_loteria/registrar_numero.html', {'form': form})


def listar_numeros(request):
    """CU-04: Listar números de lotería con soporte para búsqueda (FA-01)"""
    numeros = NumeroLoteria.objects.all().order_by('-created_at')
    search_form = BusquedaNumeroForm(request.GET or None)
    
    if request.GET.get('number') and search_form.is_valid():
        numero_search = search_form.cleaned_data.get('number', '').strip()
        if numero_search:
            numeros = numeros.filter(number__icontains=numero_search)
    
    context = {
        'numeros': numeros,
        'search_form': search_form,
        'has_results': numeros.exists()
    }
    return render(request, 'app_loteria/listar_numeros.html', context)


def actualizar_numero(request, numero_id):
    """CU-02: Actualizar número de lotería"""
    numero_obj = get_object_or_404(NumeroLoteria, pk=numero_id)
    
    if request.method == 'POST':
        form = RegistrarNumeroForm(request.POST, instance=numero_obj)
        if form.is_valid():
            numero_nuevo = form.cleaned_data['number']
            # Verificar que el número no esté duplicado (si cambió)
            if numero_nuevo != numero_obj.number:
                if NumeroLoteria.objects.filter(number=numero_nuevo).exists():
                    form.add_error('number', 'El número de lotería ya existe en el sistema.')
                else:
                    try:
                        form.save()
                        messages.success(request, f'Número actualizado correctamente a {numero_nuevo}.')
                        return redirect(reverse('app_loteria:listar_numeros'))
                    except Exception:
                        form.add_error(None, 'Error al actualizar el número. Intente nuevamente.')
            else:
                try:
                    form.save()
                    messages.success(request, 'Número actualizado correctamente.')
                    return redirect(reverse('app_loteria:listar_numeros'))
                except Exception:
                    form.add_error(None, 'Error al actualizar el número. Intente nuevamente.')
    else:
        form = RegistrarNumeroForm(instance=numero_obj)
    
    context = {
        'form': form,
        'numero_obj': numero_obj,
        'is_update': True
    }
    return render(request, 'app_loteria/actualizar_numero.html', context)


def eliminar_numero(request, numero_id):
    """CU-03: Eliminar número de lotería con confirmación"""
    numero_obj = get_object_or_404(NumeroLoteria, pk=numero_id)
    
    if request.method == 'POST':
        try:
            numero_eliminado = numero_obj.number
            numero_obj.delete()
            messages.success(request, f'Número {numero_eliminado} eliminado correctamente.')
            return redirect(reverse('app_loteria:listar_numeros'))
        except Exception:
            messages.error(request, 'Error al eliminar el número. Intente nuevamente.')
            return redirect(reverse('app_loteria:listar_numeros'))
    
    context = {
        'numero_obj': numero_obj
    }
    return render(request, 'app_loteria/confirmar_eliminacion.html', context)
