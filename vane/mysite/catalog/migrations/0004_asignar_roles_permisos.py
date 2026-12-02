from django.db import migrations

def crear_roles_y_permisos(apps, schema_editor):
    # Obtenemos los modelos dinámicamente desde el historial de Django
    Group = apps.get_model('auth', 'Group')
    Permission = apps.get_model('auth', 'Permission')
    ContentType = apps.get_model('contenttypes', 'ContentType')
    
    # Intentamos obtener el ContentType de los modelos principales del catálogo
    # Nota: Si tus modelos se llaman diferente, ajusta el 'model' minúsculo aquí.
    try:
        producto_ct = ContentType.objects.get(app_label='catalog', model='producto')
    except ContentType.DoesNotExist:
        producto_ct = None

    try:
        categoria_ct = ContentType.objects.get(app_label='catalog', model='categoria')
    except ContentType.DoesNotExist:
        categoria_ct = None

    # 1. Crear Grupo: Administrador (Tiene acceso total)
    admin_group, _ = Group.objects.get_or_create(name='Administrador')
    if producto_ct and categoria_ct:
        permisos_totales = Permission.objects.filter(content_type__in=[producto_ct, categoria_ct])
        admin_group.permissions.set(permisos_totales)

    # 2. Crear Grupo: Vendedor (Puede ver, añadir y editar productos/categorías, pero NO eliminar)
    vendedor_group, _ = Group.objects.get_or_create(name='Vendedor')
    if producto_ct and categoria_ct:
        permisos_vendedor = Permission.objects.filter(
            content_type__in=[producto_ct, categoria_ct],
            codename__in=[
                'view_producto', 'add_producto', 'change_producto',
                'view_categoria', 'add_categoria', 'change_categoria'
            ]
        )
        vendedor_group.permissions.set(permisos_vendedor)

    # 3. Crear Grupo: Cliente (Solo puede visualizar el catálogo)
    cliente_group, _ = Group.objects.get_or_create(name='Cliente')
    if producto_ct and categoria_ct:
        permisos_cliente = Permission.objects.filter(
            content_type__in=[producto_ct, categoria_ct],
            codename__in=['view_producto', 'view_categoria']
        )
        cliente_group.permissions.set(permisos_cliente)

def eliminar_roles_y_permisos(apps, schema_editor):
    Group = apps.get_model('auth', 'Group')
    Group.objects.filter(name__in=['Administrador', 'Vendedor', 'Cliente']).delete()

class Migration(migrations.Migration):

    dependencies = [
        # Asegúrate de que apunte a la última migración numérica que tengas en tu carpeta 'catalog/migrations'
        ('catalog', '0001_initial'), 
    ]

    operations = [
        migrations.RunPython(crear_roles_y_permisos, reverse_code=eliminar_roles_y_permisos),
    ]
