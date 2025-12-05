
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('cartelera_cine', '0006_reserva_descuento_aplicado_reserva_tipo_cliente_and_more'),
    ]

    operations = [
        migrations.AlterField(
            model_name='perfilcliente',
            name='fecha_alta',
            field=models.DateField(auto_now_add=True),
        ),
        migrations.AlterField(
            model_name='perfilcliente',
            name='numero_tarjeta',
            field=models.CharField(blank=True, max_length=30),
        ),
        migrations.AlterField(
            model_name='perfilcliente',
            name='tipo_cliente',
            field=models.CharField(choices=[('blue', 'Cliente BLUE'), ('purple', 'Cliente PURPLE')], default='blue', max_length=10),
        ),
        migrations.AlterField(
            model_name='reserva',
            name='asientos',
            field=models.CharField(blank=True, max_length=200),
        ),
        migrations.AlterField(
            model_name='reserva',
            name='descuento_aplicado',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=4),
        ),
        migrations.AlterField(
            model_name='reserva',
            name='metodo_pago',
            field=models.CharField(choices=[('tarjeta', 'Tarjeta'), ('efectivo', 'Efectivo'), ('paypal', 'PayPal')], default='tarjeta', max_length=20),
        ),
        migrations.AlterField(
            model_name='reserva',
            name='tipo_cliente',
            field=models.CharField(choices=[('blue', 'Cliente BLUE'), ('purple', 'Cliente PURPLE')], default='blue', max_length=10),
        ),
    ]
