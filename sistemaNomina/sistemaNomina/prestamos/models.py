from django.db import models
from nomina.models import Empleado  # Importamos desde la app nomina

class TipoPrestamo(models.Model):
    descripcion = models.CharField(max_length=100)
    tasa = models.IntegerField(default=0)

    def __str__(self):
        return self.descripcion


class Prestamo(models.Model):
    empleado = models.ForeignKey(Empleado, on_delete=models.CASCADE)
    tipo_prestamo = models.ForeignKey(TipoPrestamo, on_delete=models.CASCADE)
    fecha_prestamo = models.DateField()
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    interes = models.DecimalField(max_digits=10, decimal_places=2)
    monto_pagar = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True
    )
    numero_cuotas = models.PositiveIntegerField(default=1)
    cuota_mensual = models.DecimalField(max_digits=10, decimal_places=2, editable=False, blank=True, null=True)
    saldo = models.DecimalField(max_digits=10, decimal_places=2, editable=False, blank=True, null=True)
    bono = models.DecimalField(max_digits=10, decimal_places=2, default=0)  # Añadido bono

    def save(self, *args, **kwargs):
        # Calcular monto a pagar si no se asignó
        if self.monto_pagar is None:
            self.monto_pagar = self.monto + (self.monto * self.interes / 100)

        # Calcular cuota mensual
        if self.numero_cuotas > 0:
            self.cuota_mensual = self.monto_pagar / self.numero_cuotas
        else:
            self.cuota_mensual = self.monto_pagar

        # Inicializar saldo
        self.saldo = self.monto_pagar

        super().save(*args, **kwargs)

    def __str__(self):
        return f"Préstamo de {self.empleado.nombre} - {self.tipo_prestamo.descripcion}"
