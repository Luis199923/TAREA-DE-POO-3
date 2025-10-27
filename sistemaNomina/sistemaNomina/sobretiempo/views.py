from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Sobretiempo, TipoSobretiempo
from .forms import SobretiempoForm

# Valor por defecto de horas mensuales
HORAS_MENSUALES = 240

# ---------------------------
# LISTADO DE SOBRETIEMPOS
# ---------------------------
@login_required
def sobretiempo_list(request):
    sobretiempos = Sobretiempo.objects.select_related('empleado', 'tipo_sobretiempo')

    # Filtros opcionales
    empleado_valor = request.GET.get('empleado', '').strip()
    tipo_id = request.GET.get('tipo')
    fecha_inicio = request.GET.get('fecha_inicio')
    fecha_fin = request.GET.get('fecha_fin')

    if empleado_valor:
        # Filtrar por nombre o por ID si es un número
        if empleado_valor.isdigit():
            sobretiempos = sobretiempos.filter(empleado_id=int(empleado_valor))
        else:
            sobretiempos = sobretiempos.filter(empleado__nombre__icontains=empleado_valor)

    if tipo_id:
        sobretiempos = sobretiempos.filter(tipo_sobretiempo_id=tipo_id)
    if fecha_inicio:
        sobretiempos = sobretiempos.filter(fecha_registro__gte=fecha_inicio)
    if fecha_fin:
        sobretiempos = sobretiempos.filter(fecha_registro__lte=fecha_fin)

    tipos = TipoSobretiempo.objects.all()
    return render(request, 'nomina/sobretiempo_list.html', {'sobretiempos': sobretiempos, 'tipos': tipos})

# ---------------------------
# CREAR SOBRETIEMPO
# ---------------------------
@login_required
def sobretiempo_create(request):
    if request.method == 'POST':
        form = SobretiempoForm(request.POST)
        if form.is_valid():
            sobretiempo = form.save(commit=False)

            # Asignar valor automáticamente
            sueldo = sobretiempo.empleado.sueldo
            factor = sobretiempo.tipo_sobretiempo.factor
            sobretiempo.valor = (sueldo / HORAS_MENSUALES) * sobretiempo.numero_horas * factor

            sobretiempo.save()
            return redirect('sobretiempo:sobretiempo_list')
    else:
        form = SobretiempoForm()
    tipos = TipoSobretiempo.objects.all()
    return render(request, 'nomina/sobretiempo_form.html', {'form': form, 'tipos': tipos})

# ---------------------------
# EDITAR SOBRETIEMPO
# ---------------------------
@login_required
def sobretiempo_update(request, pk):
    sobretiempo = get_object_or_404(Sobretiempo, pk=pk)
    if request.method == 'POST':
        form = SobretiempoForm(request.POST, instance=sobretiempo)
        if form.is_valid():
            sobretiempo = form.save(commit=False)

            # Recalcular valor
            sueldo = sobretiempo.empleado.sueldo
            factor = sobretiempo.tipo_sobretiempo.factor
            sobretiempo.valor = (sueldo / HORAS_MENSUALES) * sobretiempo.numero_horas * factor

            sobretiempo.save()
            return redirect('sobretiempo:sobretiempo_list')
    else:
        form = SobretiempoForm(instance=sobretiempo)
    tipos = TipoSobretiempo.objects.all()
    return render(request, 'nomina/sobretiempo_form.html', {'form': form, 'tipos': tipos})

# ---------------------------
# ELIMINAR SOBRETIEMPO
# ---------------------------
@login_required
def sobretiempo_delete(request, pk):
    sobretiempo = get_object_or_404(Sobretiempo, pk=pk)
    if request.method == 'POST':
        sobretiempo.delete()
        return redirect('sobretiempo:sobretiempo_list')
    return render(request, 'nomina/sobretiempo_delete.html', {'sobretiempo': sobretiempo})
