from django import forms
from .models import Empleado, Nomina, NominaDetalle
import datetime


class EmpleadoForm(forms.ModelForm):
    class Meta:
        model = Empleado
        fields = ['cedula', 'nombre', 'sueldo', 'departamento', 'cargo']


class NominaForm(forms.ModelForm):
    class Meta:
        model = Nomina
        fields = ['aniomes']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Año/Mes actual como valor inicial (ej.: 202509)
        hoy = datetime.date.today()
        self.fields['aniomes'].initial = f"{hoy.year}{hoy.month:02d}"


class NominaDetalleForm(forms.ModelForm):
    class Meta:
        model = NominaDetalle
        # 👇 sueldo ya no se incluye porque viene de Empleado automáticamente
        fields = ['empleado', 'bono', 'prestamo']
        widgets = {
            'bono': forms.NumberInput(attrs={
                'step': '0.01', 'min': '0', 'placeholder': '0.00',
                'inputmode': 'decimal', 'pattern': r'^\d+(\.\d{1,2})?$',
                'title': 'Ingrese un número con hasta 2 decimales'
            }),
            'prestamo': forms.NumberInput(attrs={
                'step': '0.01', 'min': '0', 'placeholder': '0.00',
                'inputmode': 'decimal', 'pattern': r'^\d+(\.\d{1,2})?$',
                'title': 'Ingrese un número con hasta 2 decimales'
            }),
        }
        error_messages = {
            'bono': {
                'invalid': 'Ingrese un número válido (hasta 2 decimales).',
                'max_decimal_places': 'No puede tener más de 2 decimales.',
            },
            'prestamo': {
                'invalid': 'Ingrese un número válido (hasta 2 decimales).',
                'max_decimal_places': 'No puede tener más de 2 decimales.',
            },
        }
