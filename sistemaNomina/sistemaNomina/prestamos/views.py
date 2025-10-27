from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Prestamo, TipoPrestamo
from .forms import PrestamoForm, TipoPrestamoForm
from decimal import Decimal  # <- Importamos Decimal

# ---------- HOME DE PRÉSTAMOS ----------
@login_required
def home(request):
    return render(request, 'prestamos/home.html')


# ---------- TIPOS DE PRÉSTAMO ----------
@login_required
def tipo_prestamo_list(request):
    tipos = TipoPrestamo.objects.all()
    return render(request, 'prestamos/tipo_prestamo_list.html', {'tipos': tipos})

@login_required
def tipo_prestamo_create(request):
    if request.method == 'POST':
        form = TipoPrestamoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('prestamos:tipo_prestamo_list')
    else:
        form = TipoPrestamoForm()
    return render(request, 'prestamos/tipo_prestamo_form.html', {'form': form})

@login_required
def tipo_prestamo_update(request, pk):
    tipo = get_object_or_404(TipoPrestamo, pk=pk)
    if request.method == 'POST':
        form = TipoPrestamoForm(request.POST, instance=tipo)
        if form.is_valid():
            form.save()
            return redirect('prestamos:tipo_prestamo_list')
    else:
        form = TipoPrestamoForm(instance=tipo)
    return render(request, 'prestamos/tipo_prestamo_form.html', {'form': form})

@login_required
def tipo_prestamo_delete(request, pk):
    tipo = get_object_or_404(TipoPrestamo, pk=pk)
    if request.method == 'POST':
        tipo.delete()
        return redirect('prestamos:tipo_prestamo_list')
    return render(request, 'prestamos/tipo_prestamo_delete.html', {'tipo': tipo})


# ---------- PRÉSTAMOS ----------
@login_required
def prestamo_list(request):
    prestamos = Prestamo.objects.select_related('empleado', 'tipo_prestamo')
    return render(request, 'prestamos/prestamo_list.html', {'prestamos': prestamos})


@login_required
def prestamo_create(request):
    if request.method == 'POST':
        form = PrestamoForm(request.POST)
        if form.is_valid():
            prestamo = form.save(commit=False)
            
            # Asignar tipo de préstamo
            tipo_id = request.POST.get('tipo_prestamo')
            if tipo_id:
                prestamo.tipo_prestamo = TipoPrestamo.objects.get(id=tipo_id)

            # Asignar bono como Decimal
            bono = request.POST.get('bono')
            if bono:
                prestamo.bono = Decimal(bono)

            # Calcular monto a pagar incluyendo bono y porcentaje de interés
            prestamo.monto_pagar = prestamo.monto + (prestamo.monto * prestamo.interes / Decimal('100')) - prestamo.bono

            # Calcular cuota mensual y saldo
            if prestamo.numero_cuotas > 0:
                prestamo.cuota_mensual = prestamo.monto_pagar / prestamo.numero_cuotas
            else:
                prestamo.cuota_mensual = prestamo.monto_pagar
            prestamo.saldo = prestamo.monto_pagar

            prestamo.save()
            return redirect('prestamos:prestamo_list')
    else:
        form = PrestamoForm()

    tipos = TipoPrestamo.objects.all()
    return render(request, 'prestamos/prestamo_form.html', {'form': form, 'tipos': tipos})


@login_required
def prestamo_update(request, pk):
    prestamo = get_object_or_404(Prestamo, pk=pk)
    if request.method == 'POST':
        form = PrestamoForm(request.POST, instance=prestamo)
        if form.is_valid():
            prestamo = form.save(commit=False)
            
            # Asignar tipo de préstamo
            tipo_id = request.POST.get('tipo_prestamo')
            if tipo_id:
                prestamo.tipo_prestamo = TipoPrestamo.objects.get(id=tipo_id)

            # Asignar bono como Decimal
            bono = request.POST.get('bono')
            if bono:
                prestamo.bono = Decimal(bono)

            # Recalcular monto a pagar incluyendo bono e interés
            prestamo.monto_pagar = prestamo.monto + (prestamo.monto * prestamo.interes / Decimal('100')) - prestamo.bono

            # Recalcular cuota mensual y saldo
            if prestamo.numero_cuotas > 0:
                prestamo.cuota_mensual = prestamo.monto_pagar / prestamo.numero_cuotas
            else:
                prestamo.cuota_mensual = prestamo.monto_pagar
            prestamo.saldo = prestamo.monto_pagar

            prestamo.save()
            return redirect('prestamos:prestamo_list')
    else:
        form = PrestamoForm(instance=prestamo)

    tipos = TipoPrestamo.objects.all()
    return render(request, 'prestamos/prestamo_form.html', {'form': form, 'tipos': tipos})


@login_required
def prestamo_delete(request, pk):
    prestamo = get_object_or_404(Prestamo, pk=pk)
    if request.method == 'POST':
        prestamo.delete()
        return redirect('prestamos:prestamo_list')
    return render(request, 'prestamos/prestamo_delete.html', {'prestamo': prestamo})
