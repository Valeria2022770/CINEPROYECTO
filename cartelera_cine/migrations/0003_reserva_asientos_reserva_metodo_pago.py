
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('cartelera_cine', '0002_sala_pelicula_poster_url_funcion_reserva'),
    ]

    operations = [
        migrations.AddField(
            model_name='reserva',
            name='asientos',
            field=models.CharField(default=1, help_text='Ejemplo: A1,A2,A3', max_length=200),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='reserva',
            name='metodo_pago',
            field=models.CharField(choices=[('taquilla', 'Pagar en taquilla'), ('tarjeta', 'Tarjeta bancaria'), ('paypal', 'PayPal')], default='taquilla', max_length=20),
        ),
    ]
