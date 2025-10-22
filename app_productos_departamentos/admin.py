from django.contrib import admin
from .models import Departamento, Producto

@admin.register(Departamento)
class DepartamentoAdmin(admin.ModelAdmin):
    list_display = ('id_departamento', 'nombre_departamento')
    search_fields = ('nombre_departamento',)

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('id_productos', 'nombre_producto', 'precio', 'stock_disponible', 'id_departamento', 'fecha_caducidad')
    list_filter = ('id_departamento',)
    search_fields = ('nombre_producto', 'descripcion_producto')
