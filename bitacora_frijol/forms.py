from django import forms
from .models import Seguimiento

class SeguimientoForm(forms.ModelForm):
    class Meta:
        model = Seguimiento
        fields = [
            'fecha',
            'numero_dia',
            'altura',
            'metodo_riego',
            'descripcion_avance',
            'cantidad_agua',
            'foto',
        ]
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'numero_dia': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ejemplo: 3'}),
            'altura': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': 'Altura en cm'}),
            'metodo_riego': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ejemplo: Manual, aspersión...'}),
            'descripcion_avance': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Describe el progreso de la planta 🌱'}),
            'cantidad_agua': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'placeholder': 'Cantidad en ml'}),
            'foto': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'fecha': 'Fecha de seguimiento',
            'numero_dia': 'Número de día',
            'altura': 'Altura (cm)',
            'metodo_riego': 'Método de riego',
            'descripcion_avance': 'Descripción del avance',
            'cantidad_agua': 'Cantidad de agua (ml)',
            'foto': 'Foto diaria',
        }
