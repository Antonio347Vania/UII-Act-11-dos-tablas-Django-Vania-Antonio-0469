from django.urls import path
from . import views

app_name = 'app'

urlpatterns = [
    # Productos
    path('', views.listar_productos, name='productos_list'),
    path('producto/<int:producto_id>/', views.detalle_producto, name='detalle_producto'),
    path('producto/crear/', views.crear_producto, name='crear_producto'),
    path('producto/editar/<int:producto_id>/', views.editar_producto, name='editar_producto'),
    path('producto/borrar/<int:producto_id>/', views.borrar_producto, name='borrar_producto'),

    # Departamentos
    path('departamentos/', views.listar_departamentos, name='departamentos_list'),
    path('departamento/crear/', views.crear_departamento, name='crear_departamento'),
    path('departamento/editar/<int:depto_id>/', views.editar_departamento, name='editar_departamento'),
    path('departamento/borrar/<int:depto_id>/', views.borrar_departamento, name='borrar_departamento'),
]
