from django.contrib import admin
from .models import Empleado, Nomina, NominaDetalle
from .forms import NominaDetalleForm


@admin.register(Empleado)
class EmpleadoAdmin(admin.ModelAdmin):
    list_display = ('cedula', 'nombre', 'sueldo', 'departamento', 'cargo')
    search_fields = ('cedula', 'nombre')
    list_filter = ('departamento', 'cargo')


@admin.register(Nomina)
class NominaAdmin(admin.ModelAdmin):
    list_display = ('aniomes', 'tot_ing', 'tot_des', 'neto')
    search_fields = ('aniomes',)


@admin.register(NominaDetalle)
class NominaDetalleAdmin(admin.ModelAdmin):
    form = NominaDetalleForm
    list_display = ('empleado', 'nomina', 'sueldo', 'bono', 'prestamo', 'iess', 'tot_ing', 'tot_des', 'neto')
    readonly_fields = ('sueldo', 'iess', 'tot_ing', 'tot_des', 'neto')  # 👈 solo lectura
    search_fields = ('empleado__nombre', 'empleado__cedula', 'nomina__aniomes')
    list_filter = ('nomina__aniomes',)
