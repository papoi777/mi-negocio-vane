from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import HttpResponse
from .models import Producto, Categoria, Perfil
from .forms import ProductoForm, CategoriaForm, RegistroForm, LoginForm, PerfilForm

# ==================== VISTAS BÁSICAS ====================

def inicio(request):
    """Vista para la página de inicio del catálogo"""
    contexto = {
        'titulo': 'Inicio - Sistema de Gestión',
    }
    return render(request, 'catalog/inicio.html', contexto)


# ==================== VISTAS DE PRODUCTOS ====================

@login_required
@permission_required('catalog.view_producto', raise_exception=True)
def lista_productos(request):
    """Visualización del catálogo de productos"""
    productos = Producto.objects.all()
    return render(request, 'catalog/lista_productos.html', {'productos': productos})


@login_required
@permission_required('catalog.view_producto', raise_exception=True)
def detalle_producto(request, producto_id):
    """Muestra el detalle de un producto específico"""
    producto = get_object_or_404(Producto, id=producto_id)
    contexto = {'producto': producto, 'titulo': producto.nombre}
    return render(request, 'catalog/detalle_producto.html', contexto)


@login_required
@permission_required('catalog.add_producto', raise_exception=True)
def crear_producto(request):
    """Creación de productos apuntando a tu archivo original"""
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto creado exitosamente.')
            return redirect('catalog:lista_productos')
    else:
        form = ProductoForm()
    
    contexto = {'form': form, 'titulo': 'Crear Producto'}
    return render(request, 'catalog/formulario_producto.html', contexto)


@login_required
@permission_required('catalog.change_producto', raise_exception=True)
def editar_producto(request, producto_id):
    """Edición de productos apuntando a tu archivo original"""
    producto = get_object_or_404(Producto, id=producto_id)
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto actualizado exitosamente.')
            return redirect('catalog:lista_productos')
    else:
        form = ProductoForm(instance=producto)
        
    contexto = {'form': form, 'producto': producto, 'titulo': 'Editar Producto'}
    return render(request, 'catalog/formulario_producto.html', contexto)


@login_required
@permission_required('catalog.delete_producto', raise_exception=True)
def eliminar_producto(request, producto_id):
    """Eliminación de productos apuntando a tu archivo de confirmación"""
    producto = get_object_or_404(Producto, id=producto_id)
    if request.method == 'POST':
        producto.delete()
        messages.success(request, 'Producto eliminado correctamente.')
        return redirect('catalog:lista_productos')
        
    contexto = {'producto': producto, 'titulo': 'Eliminar Producto'}
    return render(request, 'catalog/confirmar_eliminar.html', contexto)


# ==================== VISTAS DE CATEGORÍAS ====================

@login_required
@permission_required('catalog.view_categoria', raise_exception=True)
def lista_categorias(request):
    """Visualización del catálogo de categorías"""
    categorias = Categoria.objects.all()
    return render(request, 'catalog/lista_categorias.html', {'categorias': categorias})


@login_required
@permission_required('catalog.add_categoria', raise_exception=True)
def crear_categoria(request):
    """Creación de categorías apuntando a tu archivo original"""
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoría creada exitosamente.')
            return redirect('catalog:lista_categorias')
    else:
        form = CategoriaForm()
        
    contexto = {'form': form, 'titulo': 'Crear Categoría'}
    return render(request, 'catalog/formulario_categoria.html', contexto)


@login_required
@permission_required('catalog.change_categoria', raise_exception=True)
def editar_categoria(request, categoria_id):
    """Edición de categorías apuntando a tu archivo original"""
    categoria = get_object_or_404(Categoria, id=categoria_id)
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoría actualizada exitosamente.')
            return redirect('catalog:lista_categorias')
    else:
        form = CategoriaForm(instance=categoria)
        
    contexto = {'form': form, 'categoria': categoria, 'titulo': 'Editar Categoría'}
    return render(request, 'catalog/formulario_categoria.html', contexto)


@login_required
@permission_required('catalog.delete_categoria', raise_exception=True)
def eliminar_categoria(request, categoria_id):
    """Eliminación de categorías apuntando a tu archivo de confirmación"""
    categoria = get_object_or_404(Categoria, id=categoria_id)
    if request.method == 'POST':
        categoria.delete()
        messages.success(request, 'Categoría eliminada correctamente.')
        return redirect('catalog:lista_categorias')
        
    contexto = {'categoria': categoria, 'titulo': 'Eliminar Categoría'}
    return render(request, 'catalog/confirmar_eliminar_categoria.html', contexto)



# ==================== VISTAS DE AUTENTICACIÓN ====================

def registro(request):
    """Vista para registrar nuevos usuarios"""
    if request.user.is_authenticated:
        return redirect('catalog:inicio')
        
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'¡Bienvenido, {user.first_name}! Tu cuenta ha sido creada exitosamente.')
            return redirect('catalog:inicio')
        else:
            messages.error(request, 'Por favor corrige los errores del formulario.')
    else:
        form = RegistroForm()
        
    contexto = {'form': form, 'titulo': 'Registro de Usuario'}
    return render(request, 'catalog/registro.html', contexto)


def iniciar_sesion(request):
    """Vista para iniciar sesión"""
    if request.user.is_authenticated:
        return redirect('catalog:inicio')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'¡Bienvenido de nuevo, {user.first_name or user.username}!')
                next_url = request.GET.get('next', 'catalog:inicio')
                return redirect(next_url)
            else:
                messages.error(request, 'Usuario o contraseña incorrectos.')
    else:
        form = LoginForm()
        
    contexto = {'form': form, 'titulo': 'Iniciar Sesión'}
    return render(request, 'catalog/login.html', contexto)


def cerrar_sesion(request):
    """Vista para cerrar sesión"""
    logout(request)
    messages.info(request, 'Has cerrado sesión correctamente.')
    return redirect('catalog:inicio')


@login_required
def perfil(request):
    """Vista para ver y editar el perfil del usuario"""
    perfil_obj, created = Perfil.objects.get_or_create(usuario=request.user)
    if request.method == 'POST':
        form = PerfilForm(request.POST, request.FILES, instance=perfil_obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'Perfil actualizado exitosamente.')
            return redirect('catalog:perfil')
    else:
        form = PerfilForm(instance=perfil_obj)
        
    contexto = {'form': form, 'perfil': perfil_obj, 'titulo': 'Mi Perfil'}
    return render(request, 'catalog/perfil.html', contexto)


@login_required
def lista_usuarios(request):
    """Vista para listar usuarios (solo para administradores)"""
    if not request.user.is_staff:
        messages.error(request, 'No tienes permiso para acceder a esta sección.')
        return redirect('catalog:inicio')
        
    usuarios = User.objects.all().order_by('username')
    contexto = {'usuarios': usuarios, 'titulo': 'Lista de Usuarios'}
    return render(request, 'catalog/lista_usuarios.html', contexto)

def error_404_view(request, exception):
    """Vista personalizada para manejar el error 404 (Página no encontrada)"""
    contexto = {
        'titulo': 'Página No Encontrada',
    }
    return render(request, 'catalog/404.html', contexto, status=404)
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Cliente
from .forms import ClienteForm

def lista_clientes(request):
    clientes = Cliente.objects.all().order_by('-fecha_registro')
    return render(request, 'tienda/lista_clientes.html', {'clientes': clientes})

def crear_cliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente registrado correctamente.')
            return redirect('catalog:lista_clientes')
    else:
        form = ClienteForm()
    return render(request, 'tienda/form_cliente.html', {'form': form, 'titulo': 'Nuevo Cliente'})

def editar_cliente(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)
    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente actualizado correctamente.')
            return redirect('catalog:lista_clientes')
    else:
        form = ClienteForm(instance=cliente)
    return render(request, 'tienda/form_cliente.html', {'form': form, 'titulo': 'Editar Cliente'})

def eliminar_cliente(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)
    if request.method == 'POST':
        cliente.delete()
        messages.success(request, 'Cliente eliminado.')
        return redirect('catalog:lista_clientes')
    return render(request, 'tienda/confirmar_eliminar.html', {'objeto': cliente, 'tipo': 'cliente', 'url_cancelar': 'catalog:lista_clientes'})

