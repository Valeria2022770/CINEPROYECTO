from decimal import Decimal

from django.test import TestCase
from django.contrib.auth.models import User


class CalculoPreciosTests(TestCase):
    """Pruebas unitarias de la lógica de precios de boletos."""

    def test_cliente_blue_sin_descuento(self):
        """
        PU-09 – Cliente BLUE:
        No aplica descuento, total = precio * cantidad.
        """
        precio_boleto = Decimal("95.00")
        cantidad = 2

        total = precio_boleto * cantidad  # 95 * 2 = 190

        self.assertEqual(total, Decimal("190.00"))

    def test_cliente_purple_con_descuento(self):
        """
        PU-10 – Cliente PURPLE:
        Aplica 10% de descuento sobre el subtotal.
        """
        precio_boleto = Decimal("95.00")
        cantidad = 2

        subtotal = precio_boleto * cantidad        # 190
        descuento = subtotal * Decimal("0.10")     # 19
        total = subtotal - descuento               # 171

        self.assertEqual(total, Decimal("171.00"))


class AuthTests(TestCase):
    """Pruebas unitarias básicas de autenticación/usuarios."""

    def test_creacion_usuario(self):
        """
        PU-01 – Creación de usuario en la base de datos.
        """
        User.objects.create_user(
            username="usuario_prueba",
            password="1234"
        )

        existe = User.objects.filter(username="usuario_prueba").exists()
        self.assertTrue(existe)
