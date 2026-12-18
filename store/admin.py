from django.contrib import admin
from .models import Producto, ImagenProducto, Pedido

class ImagenProductoInline(admin.TabularInline):
    model = ImagenProducto
    extra = 2  # Muestra 2 filas vacías listas para pegar URLs de Cloudinary

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "precio", "tallas", "colores", "activo")
    inlines = [ImagenProductoInline]

admin.site.register(Pedido)