
import django.db.models.deletion
from decimal import Decimal
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('cartelera_cine', '0005_alter_reserva_asientos_alter_reserva_metodo_pago'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.AddField(
            model_name='reserva',
            name='descuento_aplicado',
            field=models.DecimalField(decimal_places=2, default=Decimal('0.00'), max_digits=8),
        ),
        migrations.AddField(
            model_name='reserva',
            name='tipo_cliente',
            field=models.CharField(choices=[('BLUE', 'Cliente Blue'), ('PURPLE', 'Cliente Purple VIP')], default='BLUE', max_length=10),
        ),
        migrations.AlterField(
            model_name='reserva',
            name='asientos',
            field=models.CharField(blank=True, help_text='Códigos de asientos separados por coma (A1,A2,B3...)', max_length=200),
        ),
        migrations.AlterField(
            model_name='reserva',
            name='metodo_pago',
            field=models.CharField(blank=True, help_text='tarjeta / efectivo / paypal, etc.', max_length=20),
        ),
        migrations.CreateModel(
            name='PerfilCliente',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('tipo_cliente', models.CharField(choices=[('BLUE', 'Cliente Blue'), ('PURPLE', 'Cliente Purple VIP')], default='BLUE', max_length=10)),
                ('numero_tarjeta', models.CharField(blank=True, help_text='Número de tarjeta (Blue/Purple)', max_length=20)),
                ('fecha_alta', models.DateTimeField(auto_now_add=True)),
                ('user', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
            ],
        ),
    ]
