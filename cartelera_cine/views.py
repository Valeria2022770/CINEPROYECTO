from decimal import Decimal
from django.db import IntegrityError

from django.contrib.auth import logout
from django.contrib.auth import login as auth_login, authenticate
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect

from .forms import CustomUserCreationForm
from .models import (
    Pelicula,
    Funcion,
    Reserva,
    PerfilCliente,
    ComboSnack,
    ExtraReserva,
)

def register(request):
    """
    Permite crear cuenta sin que el sistema se caiga si el usuario ya existe.
    """
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            try:
                user = form.save()
            except IntegrityError:
                form.add_error(
                    "username",
                    "Este nombre de usuario ya está registrado. Elige otro."
                )
            else:
                username = form.cleaned_data.get("username")
                password = form.cleaned_data.get("password1")
                user = authenticate(username=username, password=password)
                if user is not None:
                    auth_login(request, user)
                    return redirect("home")

    else:
        form = CustomUserCreationForm()

    return render(request, "registration/register.html", {"form": form})

def logout_view(request):
    logout(request)
    return redirect("home")

def home(request):
    peliculas = Pelicula.objects.all()
    funciones = Funcion.objects.order_by("fecha", "hora_inicio")[:10]

    return render(
        request,
        "cartelera_cine/home.html",
        {"peliculas": peliculas, "funciones": funciones},
    )

@login_required
def reservar_funcion(request, funcion_id):
    funcion = get_object_or_404(Funcion, pk=funcion_id)

    filas = ["A", "B", "C", "D", "E", "F", "G", "H", "I"]
    columnas = range(1, 20)

    asientos_matriz = [
        {"fila": fila, "asientos": [f"{fila}{c}" for c in columnas]}
        for fila in filas
    ]

    ocupados = set()
    for r in Reserva.objects.filter(funcion=funcion):
        if r.asientos:
            for a in r.asientos.split(","):
                if a.strip():
                    ocupados.add(a.strip())

    error = None

    if request.method == "POST":
        asientos_str = request.POST.get("asientos", "").strip()
        metodo_pago = request.POST.get("metodo_pago", "")

        if not asientos_str:
            error = "Debes seleccionar al menos un asiento."
        else:
            seleccionados = [a for a in asientos_str.split(",") if a]
            cantidad = len(seleccionados)
            total_boletos = cantidad * funcion.precio

            perfil = getattr(request.user, "perfilcliente", None)
            tipo_cliente = perfil.tipo_cliente if perfil else "BLUE"

            descuento_aplicado = (
                total_boletos * Decimal("0.10") if tipo_cliente == "PURPLE" else 0
            )

            reserva = Reserva.objects.create(
                usuario=request.user,
                funcion=funcion,
                cantidad_boletos=cantidad,
                total_pagado=total_boletos - descuento_aplicado,
                asientos=asientos_str,
                metodo_pago=metodo_pago,
                tipo_cliente=tipo_cliente,
                descuento_aplicado=descuento_aplicado,
            )

            return redirect("agregar_extras", reserva_id=reserva.id)

    return render(
        request,
        "cartelera_cine/reservar.html",
        {
            "funcion": funcion,
            "asientos_matriz": asientos_matriz,
            "ocupados": ocupados,
            "error": error,
        },
    )

@login_required
def agregar_extras(request, reserva_id):
    reserva = get_object_or_404(Reserva, pk=reserva_id, usuario=request.user)
    combos = ComboSnack.objects.all()

    if request.method == "POST":
        ExtraReserva.objects.filter(reserva=reserva).delete()

        for combo in combos:
            cantidad = int(request.POST.get(f"combo_{combo.id}", "0") or 0)
            if cantidad > 0:
                ExtraReserva.objects.create(
                    reserva=reserva,
                    combo=combo,
                    cantidad=cantidad,
                )

        return redirect("resumen_reserva", reserva_id=reserva.id)

    extras_existentes = reserva.extras.select_related("combo")
    total_extras = sum((e.subtotal for e in extras_existentes), Decimal("0.00"))

    return render(
        request,
        "cartelera_cine/agregar_extras.html",
        {
            "reserva": reserva,
            "combos": combos,
            "extras_existentes": extras_existentes,
            "total_extras": total_extras,
        },
    )

@login_required
def resumen_reserva(request, reserva_id):
    reserva = get_object_or_404(Reserva, pk=reserva_id, usuario=request.user)
    extras = reserva.extras.select_related("combo")

    total_extras = sum((e.subtotal for e in extras), Decimal("0.00"))
    total_final = reserva.total_pagado + total_extras

    return render(
        request,
        "cartelera_cine/reserva_exitosa.html",
        {
            "reserva": reserva,
            "extras": extras,
            "total_extras": total_extras,
            "total_final": total_final,
        },
    )

@login_required
def editar_reserva(request, reserva_id):
    reserva = get_object_or_404(Reserva, pk=reserva_id, usuario=request.user)
    funcion = reserva.funcion

    filas = ["A", "B", "C", "D", "E", "F", "G", "H", "I"]
    columnas = range(1, 20)

    asientos_matriz = [
        {"fila": fila, "asientos": [f"{fila}{c}" for c in columnas]}
        for fila in filas
    ]

    ocupados = set()
    reservas_otros = Reserva.objects.filter(funcion=funcion).exclude(id=reserva.id)
    for r in reservas_otros:
        if r.asientos:
            for a in r.asientos.split(","):
                if a.strip():
                    ocupados.add(a.strip())

    asientos_actuales = (
        [a.strip() for a in reserva.asientos.split(",") if a]
        if reserva.asientos else []
    )

    error = None

    if request.method == "POST":
        asientos_str = request.POST.get("asientos", "").strip()

        if not asientos_str:
            error = "Debes seleccionar al menos un asiento."
        else:
            seleccionados = [a for a in asientos_str.split(",") if a]
            cantidad = len(seleccionados)
            total_boletos = cantidad * funcion.precio

            tipo_cliente = reserva.tipo_cliente

            descuento_aplicado = (
                total_boletos * Decimal("0.10") if tipo_cliente == "PURPLE" else 0
            )

            reserva.asientos = asientos_str
            reserva.cantidad_boletos = cantidad
            reserva.total_pagado = total_boletos - descuento_aplicado
            reserva.descuento_aplicado = descuento_aplicado
            reserva.save()

            return redirect("agregar_extras", reserva_id=reserva.id)

    return render(
        request,
        "cartelera_cine/editar_reserva.html",
        {
            "reserva": reserva,
            "funcion": funcion,
            "asientos_matriz": asientos_matriz,
            "ocupados": ocupados,
            "asientos_actuales": asientos_actuales,
            "error": error,
        },
    )

@login_required
def mis_reservas(request):
    reservas = Reserva.objects.filter(usuario=request.user).order_by("-fecha_reserva")
    return render(request, "cartelera_cine/mis_reservas.html", {"reservas": reservas})

@login_required
def cancelar_reserva(request, reserva_id):
    reserva = get_object_or_404(Reserva, pk=reserva_id, usuario=request.user)
    reserva.estado = "cancelada"
    reserva.save()
    return redirect("mis_reservas")
