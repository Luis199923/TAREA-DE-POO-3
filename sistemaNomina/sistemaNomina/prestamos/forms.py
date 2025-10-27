from django import forms
from .models import Prestamo, TipoPrestamo

class TipoPrestamoForm(forms.ModelForm):
    class Meta:
        model = TipoPrestamo
        fields = ['descripcion', 'tasa']
        labels = {
            'descripcion': 'Descripción del tipo de préstamo',
            'tasa': 'Tasa (%)',
        }

class PrestamoForm(forms.ModelForm):
    bono = forms.ChoiceField(
        choices=[(0, '0'), (50, '50'), (100, '100'), (200, '200')],
        initial=0,
        label='Bono',
    )
    
    class Meta:
        model = Prestamo
        fields = [
            'empleado',
            'tipo_prestamo',
            'fecha_prestamo',
            'monto',
            'interes',
            'monto_pagar',
            'numero_cuotas',
            'bono',
        ]
        labels = {
            'empleado': 'Empleado',
            'tipo_prestamo': 'Tipo de préstamo',
            'fecha_prestamo': 'Fecha del préstamo',
            'monto': 'Monto del préstamo',
            'interes': 'Interés (%)',
            'monto_pagar': 'Monto total a pagar',
            'numero_cuotas': 'Número de cuotas',
        }
        widgets = {
            'fecha_prestamo': forms.DateInput(attrs={'type': 'date'}),
        }
