from django.contrib import admin
from .models import Categoria, Producto, Cliente

admin.site.site_header = "administracion"
admin.site.site_title = "la tienda de snoopy"
admin.site.index_title = "Panel de Administración"


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'descripcion')
    search_fields = ('nombre',)
    ordering = ('nombre',)


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'email', 'telefono', 'fecha_registro')
    search_fields = ('nombre', 'email')
    ordering = ('nombre',)


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'precio', 'stock', 'categoria', 'activo', 'fecha_creacion', 'estado_stock')
    list_filter = ('activo', 'categoria', 'fecha_creacion')
    search_fields = ('nombre', 'descripcion')
    list_editable = ('precio', 'stock', 'activo')
    ordering = ('nombre',)
    date_hierarchy = 'fecha_creacion'
    actions = ['marcar_inactivos']

    def estado_stock(self, obj):
        if obj.stock > 0:
            return "Disponible"
        return "Agotado"

    estado_stock.short_description = "Estado del stock"

    def marcar_inactivos(self, request, queryset):
        queryset.update(activo=False)
        self.message_user(
            request,
            "Los productos seleccionados fueron marcados como inactivos."
        )

    marcar_inactivos.short_description = "Marcar productos como inactivos"