from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.views import View
from django.contrib import messages
from .models import Empleado, Nomina, NominaDetalle
from .forms import EmpleadoForm, NominaForm, NominaDetalleForm
from datetime import date

# ---------- REGISTRO ----------
def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Usuario creado correctamente. Ahora puedes iniciar sesión.")
            return redirect("login")
    else:
        form = UserCreationForm()
    return render(request, "registration/register.html", {"form": form})


# ---------- LOGOUT VÍA GET ----------
class LogoutGetView(View):
    def get(self, request):
        logout(request)
        return redirect('home')  # Redirige a inicio


# ---------- HOME ----------
@login_required
def home(request):
    ultima_nomina = Nomina.objects.last()
    detalles = NominaDetalle.objects.filter(nomina=ultima_nomina) if ultima_nomina else []
    total_empleados = Empleado.objects.count()
    total_nominas = Nomina.objects.count()

    return render(request, 'nomina/home.html', {
        'ultima_nomina': ultima_nomina,
        'detalles': detalles,
        'total_empleados': total_empleados,
        'total_nominas': total_nominas,
    })


# ---------- EMPLEADOS ----------
@login_required
def empleado_list(request):
    empleados = Empleado.objects.all().order_by('nombre')
    return render(request, 'nomina/empleado_list.html', {'object_list': empleados})

@login_required
def empleado_create(request):
    if request.method == 'POST':
        form = EmpleadoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('empleado_list')
    else:
        form = EmpleadoForm()
    return render(request, 'nomina/empleado_form.html', {'form': form})

@login_required
def empleado_update(request, pk):
    empleado = get_object_or_404(Empleado, pk=pk)
    if request.method == 'POST':
        form = EmpleadoForm(request.POST, instance=empleado)
        if form.is_valid():
            form.save()
            return redirect('empleado_list')
    else:
        form = EmpleadoForm(instance=empleado)
    return render(request, 'nomina/empleado_form.html', {'form': form})

@login_required
def empleado_delete(request, pk):
    empleado = get_object_or_404(Empleado, pk=pk)
    if request.method == 'POST':
        empleado.delete()
        return redirect('empleado_list')
    return render(request, 'nomina/empleado_delete.html', {'empleado': empleado})


# ---------- NÓMINAS ----------
@login_required
def nomina_list(request):
    nominas = Nomina.objects.all().order_by('-aniomes')
    return render(request, 'nomina/nomina_list.html', {'object_list': nominas})

@login_required
def nomina_create(request):
    if request.method == 'POST':
        form = NominaForm(request.POST)
        if form.is_valid():
            nomina = form.save()
            return redirect('nomina_detail', pk=nomina.pk)
    else:
        hoy = date.today()
        form = NominaForm(initial={'aniomes': f'{hoy.year}{hoy.month:02d}'})
    return render(request, 'nomina/nomina_form.html', {'form': form})

@login_required
def nomina_detail(request, pk):
    nomina = get_object_or_404(Nomina, pk=pk)
    detalles = NominaDetalle.objects.filter(nomina=nomina).select_related('empleado')

    if request.method == 'POST':
        form = NominaDetalleForm(request.POST)
        if form.is_valid():
            detalle = form.save(commit=False)
            detalle.nomina = nomina
            detalle.save()
            return redirect('nomina_detail', pk=nomina.pk)
    else:
        form = NominaDetalleForm(initial={'bono': 0.00, 'prestamo': 0.00})

    return render(request, 'nomina/nomina_detail.html', {
        'nomina': nomina,
        'detalles': detalles,
        'form': form,
    })

@login_required
def nomina_delete(request, pk):
    nomina = get_object_or_404(Nomina, pk=pk)
    if request.method == 'POST':
        nomina.delete()
        return redirect('nomina_list')
    return render(request, 'nomina/nomina_delete.html', {'nomina': nomina})
