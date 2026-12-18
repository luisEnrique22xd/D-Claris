from django.db import models

from django.db import models

from django.db import models

class Producto(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    tallas = models.CharField(max_length=100, default="CH,M,G,EX")
    colores = models.CharField(
        max_length=200,
        blank=True,
        default="",
        help_text="Ej: Negro, Beige, Vino"
    )
    imagen_url = models.URLField(max_length=500, blank=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre


class ImagenProducto(models.Model):
    producto = models.ForeignKey(
        Producto,
        on_delete=models.CASCADE,
        related_name="imagenes_extra"
    )
    color = models.CharField(
        max_length=50,
        blank=True,
        default="",
        help_text="Opcional: escribe el mismo nombre del color (ej: Negro, Beige)"
    )
    imagen_url = models.URLField(max_length=500)
    orden = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["orden", "id"]

    def __str__(self):
        return f"{self.producto.nombre} - {self.color or 'General'}"

class Pedido(models.Model):
    ESTADOS = [
        ('PENDIENTE', 'Pendiente'),
        ('PAGADO', 'Pagado'),
        ('ENVIADO', 'Enviado'),
        ('CANCELADO', 'Cancelado'),
    ]
    cliente_nombre = models.CharField(max_length=150)
    cliente_telefono = models.CharField(max_length=30)
    cliente_direccion = models.TextField(blank=True)
    items = models.JSONField()
    total = models.DecimalField(max_digits=10, decimal_places=2)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='PENDIENTE')
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pedido #{self.id} - {self.cliente_nombre}"