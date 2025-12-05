
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('cartelera_cine', '0001_initial'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Sala',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nombre', models.CharField(max_length=40, unique=True)),
                ('capacidad', models.PositiveIntegerField()),
                ('formato', models.CharField(default='2D', max_length=10)),
            ],
        ),
        migrations.AddField(
            model_name='pelicula',
            name='poster_url',
            field=models.URLField(blank=True),
        ),
        migrations.CreateModel(
            name='Funcion',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('fecha', models.DateField()),
                ('hora_inicio', models.TimeField()),
                ('precio', models.DecimalField(decimal_places=2, max_digits=8)),
                ('pelicula', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='cartelera_cine.pelicula')),
                ('sala', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='cartelera_cine.sala')),
            ],
            options={
                'unique_together': {('sala', 'fecha', 'hora_inicio')},
            },
        ),
        migrations.CreateModel(
            name='Reserva',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('cantidad_boletos', models.PositiveIntegerField()),
                ('total_pagado', models.DecimalField(decimal_places=2, max_digits=8)),
                ('fecha_reserva', models.DateTimeField(auto_now_add=True)),
                ('estado', models.CharField(choices=[('activa', 'Activa'), ('cancelada', 'Cancelada'), ('usada', 'Usada')], default='activa', max_length=10)),
                ('funcion', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='cartelera_cine.funcion')),
                ('usuario', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
            ],
        ),
    ]
