
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Pelicula',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('titulo', models.CharField(max_length=120)),
                ('genero', models.CharField(max_length=50)),
                ('duracion_min', models.PositiveIntegerField()),
                ('clasificacion', models.CharField(max_length=10)),
                ('sinopsis', models.TextField(blank=True)),
            ],
        ),
    ]
