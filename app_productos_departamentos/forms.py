from django import forms
from .models import Producto, Departamento

class ProductoForm(forms.ModelForm):
    fecha_caducidad = forms.DateField(required=False, widget=forms.DateInput(attrs={'type': 'date'}))

    class Meta:
        model = Producto
        fields = ['nombre_producto', 'descripcion_producto', 'precio', 'stock_disponible', 'id_departamento', 'fecha_caducidad', 'imagen']

class DepartamentoForm(forms.ModelForm):
    class Meta:
        model = Departamento
        fields = ['nombre_departamento', 'descripcion']
