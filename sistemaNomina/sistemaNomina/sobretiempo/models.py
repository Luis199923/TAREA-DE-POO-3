from django.db import models
from decimal import Decimal, ROUND_HALF_UP
from nomina.models import Empleado  # traemos el modelo de empleados

# ---------- Tipos de Sobretiempo ----------
class TipoSobretiempo(models.Model):
    codigo = models.CharField(max_length=10)  # Ej: "H50", "H100"
    descripcion = models.CharField(max_length=100)  # Ej: "Horas al 50%", "Horas al 100%"
    factor = models.DecimalField(max_digits=4, decimal_places=2)  # Ej: 1.50, 2.00

    def __str__(self):
        return self.descripcion

# ---------- Sobretiempos ----------
class Sobretiempo(models.Model):
    empleado = models.ForeignKey(Empleado, on_delete=models.CASCADE)
    fecha_registro = models.DateField()
    tipo_sobretiempo = models.ForeignKey(TipoSobretiempo, on_delete=models.CASCADE)
    numero_horas = models.DecimalField(max_digits=6, decimal_places=2)
    valor = models.DecimalField(max_digits=10, decimal_places=2)

    def save(self, *args, **kwargs):
        # Valor = (sueldo_mensual / 240) * numero_horas * factor
        horas_mensuales = Decimal('240')
        self.valor = (self.empleado.sueldo / horas_mensuales) * self.numero_horas * self.tipo_sobretiempo.factor
        self.valor = self.valor.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.empleado.nombre} - {self.tipo_sobretiempo.descripcion} ({self.numero_horas}h)"
