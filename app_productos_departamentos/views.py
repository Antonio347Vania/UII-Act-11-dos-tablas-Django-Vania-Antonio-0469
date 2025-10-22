from django.shortcuts import render, get_object_or_404, redirect
from .models import Producto, Departamento
from .forms import ProductoForm, DepartamentoForm

# Productos
def listar_productos(request):
    productos = Producto.objects.select_related('id_departamento').all()
    return render(request, 'productos_list.html', {'productos': productos})

def detalle_producto(request, producto_id):
    producto = get_object_or_404(Producto, id_productos=producto_id)
    return render(request, 'producto_detalle.html', {'producto': producto})

def crear_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('app:productos_list')
    else:
        form = ProductoForm()
    return render(request, 'producto_form.html', {'form': form, 'titulo': 'Crear Producto'})

def editar_producto(request, producto_id):
    producto = get_object_or_404(Producto, id_productos=producto_id)
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            form.save()
            return redirect('app:detalle_producto', producto_id=producto.id_productos)
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'producto_form.html', {'form': form, 'titulo': 'Editar Producto'})

def borrar_producto(request, producto_id):
    producto = get_object_or_404(Producto, id_productos=producto_id)
    if request.method == 'POST':
        producto.delete()
        return redirect('app:productos_list')
    return render(request, 'confirmar_borrar_producto.html', {'producto': producto})

# Departamentos
def listar_departamentos(request):
    departamentos = Departamento.objects.all()
    return render(request, 'departamentos_list.html', {'departamentos': departamentos})

def crear_departamento(request):
    if request.method == 'POST':
        form = DepartamentoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('app:departamentos_list')
    else:
        form = DepartamentoForm()
    return render(request, 'departamento_form.html', {'form': form, 'titulo': 'Crear Departamento'})

def editar_departamento(request, depto_id):
    departamento = get_object_or_404(Departamento, id_departamento=depto_id)
    if request.method == 'POST':
        form = DepartamentoForm(request.POST, instance=departamento)
        if form.is_valid():
            form.save()
            return redirect('app:departamentos_list')
    else:
        form = DepartamentoForm(instance=departamento)
    return render(request, 'departamento_form.html', {'form': form, 'titulo': 'Editar Departamento'})

def borrar_departamento(request, depto_id):
    departamento = get_object_or_404(Departamento, id_departamento=depto_id)
    if request.method == 'POST':
        departamento.delete()
        return redirect('app:departamentos_list')
    return render(request, 'confirmar_borrar_departamento.html', {'departamento': departamento})
