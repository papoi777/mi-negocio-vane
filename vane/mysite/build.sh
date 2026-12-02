#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
python PROYECTO_NEGOCIO/manage.py collectstatic --no-input
python PROYECTO_NEGOCIO/manage.py migrate

# Crea superusuario y datos iniciales si no existen
python PROYECTO_NEGOCIO/manage.py shell -c "
from django.contrib.auth import get_user_model
from tienda.models import Cliente, Categoria, Producto

U = get_user_model()
u, _ = U.objects.get_or_create(username='vanesa', defaults={'is_staff': True, 'is_superuser': True})
u.set_password('pulga1234')
u.save()

if not Cliente.objects.exists():
    Cliente.objects.create(nombre='Ana López', email='ana@ejemplo.com')
"
python PROYECTO_NEGOCIO/manage.py shell -c "
from tienda.models import Categoria, Producto, Cliente
cat, _ = Categoria.objects.get_or_create(nombre='General', defaults={'descripcion': 'Productos principales'})
if not Producto.objects.exists():
    Producto.objects.create(nombre='Producto Ejemplo', descripcion='Descripción inicial', precio=150.00, stock=10, categoria=cat)
if not Cliente.objects.exists():
    Cliente.objects.create(nombre='María García', email='maria@ejemplo.com', telefono='5512345678', direccion='Av. Central 123')
"
