from django.contrib import admin
from .models import Pelicula, Sala, Funcion, Reserva, PerfilCliente


@admin.register(Pelicula)
class PeliculaAdmin(admin.ModelAdmin):
    list_display = ("titulo", "genero", "duracion_min", "clasificacion")
    search_fields = ("titulo", "genero")


@admin.register(Sala)
class SalaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "capacidad", "formato")


@admin.register(Funcion)
class FuncionAdmin(admin.ModelAdmin):
    list_display = ("pelicula", "sala", "fecha", "hora_inicio", "precio")
    list_filter = ("fecha", "sala", "pelicula")


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "usuario",
        "funcion",
        "cantidad_boletos",
        "total_pagado",
        "tipo_cliente",
        "descuento_aplicado",
        "estado",
        "fecha_reserva",
    )
    list_filter = ("estado", "funcion__fecha", "tipo_cliente")
    search_fields = ("usuario__username", "funcion__pelicula__titulo")


@admin.register(PerfilCliente)
class PerfilClienteAdmin(admin.ModelAdmin):
    list_display = ("user", "tipo_cliente", "numero_tarjeta", "fecha_alta")
    list_filter = ("tipo_cliente",)
    search_fields = ("user__username", "numero_tarjeta")

from .models import ComboSnack, ExtraReserva

@admin.register(ComboSnack)
class ComboSnackAdmin(admin.ModelAdmin):
    list_display = ("nombre", "precio")
    search_fields = ("nombre",)


@admin.register(ExtraReserva)
class ExtraReservaAdmin(admin.ModelAdmin):
    list_display = ("reserva", "combo", "cantidad")
    list_filter = ("combo",)
