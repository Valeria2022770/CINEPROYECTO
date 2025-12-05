
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('cartelera_cine', '0003_reserva_asientos_reserva_metodo_pago'),
    ]

    operations = [
        migrations.AlterField(
            model_name='reserva',
            name='asientos',
            field=models.CharField(blank=True, default='', help_text='Ejemplo: A1,A2,A3', max_length=200),
        ),
    ]
