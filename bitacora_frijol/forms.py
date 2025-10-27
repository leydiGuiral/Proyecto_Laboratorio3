from django import forms
from .models import Seguimiento

class SeguimientoForm(forms.ModelForm):
    class Meta:
        model = Seguimiento
        fields = [
            'dia',
            'altura',
            'metodo_riego',
            'observacion',
            'descripcion',
            'estado',
            'cantidad_agua',
            'fecha_riego',
            'foto',
        ]
        widgets = {
            'fecha_riego': forms.DateInput(attrs={'type': 'date'}),
            'observacion': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Ejemplo: La planta creció 2 cm...'}),
            'descripcion': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Descripción breve del seguimiento'}),
        }
        labels = {
            'dia': 'Número de día',
            'altura': 'Altura (cm)',
            'metodo_riego': 'Método de riego',
            'observacion': 'Observación',
            'descripcion': 'Descripción del avance',
            'estado': 'Estado general',
            'cantidad_agua': 'Cantidad de agua (ml)',
            'fecha_riego': 'Fecha del seguimiento',
            'foto': 'Foto diaria',
        }
