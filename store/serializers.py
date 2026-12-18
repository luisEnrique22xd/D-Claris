from rest_framework import serializers
from .models import Producto, ImagenProducto, Pedido


class ImagenProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImagenProducto
        fields = ["id", "color", "imagen_url", "orden"]


class ProductoSerializer(serializers.ModelSerializer):
    imagenes_extra = ImagenProductoSerializer(many=True, read_only=True)

    class Meta:
        model = Producto
        fields = [
            "id",
            "nombre",
            "descripcion",
            "precio",
            "tallas",
            "colores",
            "imagen_url",
            "imagenes_extra",
            "activo",
        ]


class PedidoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pedido
        fields = "__all__"