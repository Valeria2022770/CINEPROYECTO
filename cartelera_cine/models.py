from django.db import models
from django.contrib.auth.models import User


class Pelicula(models.Model):
    titulo = models.CharField(max_length=120)
    genero = models.CharField(max_length=50)
    duracion_min = models.PositiveIntegerField()  # duración en minutos
    clasificacion = models.CharField(max_length=10)  # p. ej. B, PG-13
    sinopsis = models.TextField(blank=True)
    poster_url = models.URLField(blank=True)  # opcional: URL del póster

    def __str__(self):
        return self.titulo


class Sala(models.Model):
    nombre = models.CharField(max_length=40, unique=True)
    capacidad = models.PositiveIntegerField()
    formato = models.CharField(
        max_length=10,
        default='2D'
    )  # 2D, 3D, IMAX, etc.

    def __str__(self):
        return self.nombre


class Funcion(models.Model):
    pelicula = models.ForeignKey(Pelicula, on_delete=models.PROTECT)
    sala = models.ForeignKey(Sala, on_delete=models.PROTECT)
    fecha = models.DateField()
    hora_inicio = models.TimeField()
    precio = models.DecimalField(max_digits=8, decimal_places=2)

    class Meta:
        unique_together = ('sala', 'fecha', 'hora_inicio')  # no duplicar función

    def __str__(self):
        return f'{self.pelicula} - {self.fecha} {self.hora_inicio} - {self.sala}'


class Reserva(models.Model):
    ESTADOS = [
        ('activa', 'Activa'),
        ('cancelada', 'Cancelada'),
        ('usada', 'Usada'),
    ]

    TIPOS_CLIENTE = [
        ('blue', 'Cliente BLUE'),
        ('purple', 'Cliente PURPLE'),
    ]

    METODOS_PAGO = [
        ('tarjeta', 'Tarjeta'),
        ('efectivo', 'Efectivo'),
        ('paypal', 'PayPal'),
    ]

    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    funcion = models.ForeignKey(Funcion, on_delete=models.PROTECT)
    cantidad_boletos = models.PositiveIntegerField()
    total_pagado = models.DecimalField(max_digits=8, decimal_places=2)
    fecha_reserva = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=10, choices=ESTADOS, default='activa')

    # Asientos elegidos, ejemplo: "A1,A2,B3"
    asientos = models.CharField(max_length=200, blank=True)

    # Método de pago
    metodo_pago = models.CharField(
        max_length=20,
        choices=METODOS_PAGO,
        default='tarjeta'
    )

    # Tipo de cliente usado en la reserva (por si cambian después)
    tipo_cliente = models.CharField(
        max_length=10,
        choices=TIPOS_CLIENTE,
        default='blue'
    )

    # Descuento aplicado en esta reserva (ej. 0.10 = 10%)
    descuento_aplicado = models.DecimalField(
        max_digits=4,
        decimal_places=2,
        default=0
    )

    def __str__(self):
        return f'Reserva {self.id} - {self.usuario} - {self.funcion}'


class PerfilCliente(models.Model):
    """
    Perfil extra para el usuario:
    - tipo_cliente: BLUE o PURPLE
    - numero_tarjeta: código de la tarjeta de cliente
    """

    TIPO_CLIENTE_CHOICES = [
        ('blue', 'Cliente BLUE'),
        ('purple', 'Cliente PURPLE'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    tipo_cliente = models.CharField(
        max_length=10,
        choices=TIPO_CLIENTE_CHOICES,
        default='blue'
    )
    numero_tarjeta = models.CharField(max_length=30, blank=True)
    fecha_alta = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} ({self.tipo_cliente})"

# --- Confitería: palomitas, refrescos, combos ---


class ComboSnack(models.Model):
    """
    Catálogo de productos de dulcería (palomitas, combos, etc.).
    """
    nombre = models.CharField(max_length=80)
    descripcion = models.TextField(blank=True)
    precio = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"{self.nombre} (${self.precio})"


class ExtraReserva(models.Model):
    """
    Productos de dulcería asociados a una reserva concreta.
    """
    reserva = models.ForeignKey(
        Reserva,
        on_delete=models.CASCADE,
        related_name='extras'
    )
    combo = models.ForeignKey(
        ComboSnack,
        on_delete=models.PROTECT
    )
    cantidad = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.cantidad} x {self.combo.nombre} (Reserva {self.reserva_id})"

    @property
    def subtotal(self):
        return self.cantidad * self.combo.precio
