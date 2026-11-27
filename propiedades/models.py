from django.db import models


class Propiedad(models.Model):
    TIPOS = [
        ('Departamento', 'Departamento'),
        ('Casa', 'Casa'),
        ('Oficina', 'Oficina'),
        ('Local comercial', 'Local comercial'),
    ]

    ESTADOS = [
        ('Disponible', 'Disponible'),
        ('Arrendada', 'Arrendada'),
        ('Inactiva', 'Inactiva'),
    ]

    tipo = models.CharField(max_length=30, choices=TIPOS)
    direccion = models.CharField(max_length=200)
    region = models.CharField(max_length=100)
    comuna = models.CharField(max_length=100)
    superficie = models.PositiveIntegerField()
    dormitorios = models.PositiveIntegerField(default=0)
    banos = models.PositiveIntegerField(default=0)
    estacionamientos = models.PositiveIntegerField(default=0)
    descripcion = models.TextField(blank=True)
    valor_arriendo = models.PositiveIntegerField()
    gastos_comunes = models.PositiveIntegerField(default=0)
    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='Disponible'
    )
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.tipo} - {self.direccion}"
