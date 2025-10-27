from django import forms
from .models import Sobretiempo

class SobretiempoForm(forms.ModelForm):
    class Meta:
        model = Sobretiempo
        fields = ['empleado', 'tipo_sobretiempo', 'numero_horas', 'fecha_registro']
        widgets = {
            'fecha_registro': forms.DateInput(attrs={'type': 'date'}),
        }
