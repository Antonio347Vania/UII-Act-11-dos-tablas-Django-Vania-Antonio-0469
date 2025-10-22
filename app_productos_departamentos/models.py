from django.db import models

class Departamento(models.Model):
    id_departamento = models.AutoField(primary_key=True)
    nombre_departamento = models.CharField(max_length=120)
    descripcion = models.TextField(blank=True)

    class Meta:
        verbose_name = "Departamento"
        verbose_name_plural = "Departamentos"
        db_table = "departamentos"

    def __str__(self):
        return self.nombre_departamento


class Producto(models.Model):
    id_productos = models.AutoField(primary_key=True)
    nombre_producto = models.CharField(max_length=150)
    descripcion_producto = models.TextField(blank=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock_disponible = models.IntegerField()
    id_departamento = models.ForeignKey(
        Departamento, on_delete=models.CASCADE, related_name='productos'
    )
    fecha_caducidad = models.DateField(blank=True, null=True)
    imagen = models.ImageField(upload_to='productos/', blank=True, null=True)

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        db_table = "productos"

    def __str__(self):
        return self.nombre_producto
