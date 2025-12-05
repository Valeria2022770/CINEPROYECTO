
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('cartelera_cine', '0004_alter_reserva_asientos'),
    ]

    operations = [
        migrations.AlterField(
            model_name='reserva',
            name='asientos',
            field=models.CharField(blank=True, max_length=200),
        ),
        migrations.AlterField(
            model_name='reserva',
            name='metodo_pago',
            field=models.CharField(blank=True, max_length=30),
        ),
    ]
