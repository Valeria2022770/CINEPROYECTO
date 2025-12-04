from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views

from cartelera_cine.views import (
    home,
    reservar_funcion,
    mis_reservas,
    cancelar_reserva,
    agregar_extras,
    resumen_reserva,
    register,
    logout_view,   
    editar_reserva, 
)

urlpatterns = [
    path("admin/", admin.site.urls),

    path("", home, name="home"),

    path("reservar/<int:funcion_id>/", reservar_funcion, name="reservar_funcion"),
    path("mis-reservas/", mis_reservas, name="mis_reservas"),
    path("reservas/<int:reserva_id>/cancelar/", cancelar_reserva, name="cancelar_reserva"),
    path('reservas/<int:reserva_id>/cancelar/', cancelar_reserva, name='cancelar_reserva'),
    path('reservas/<int:reserva_id>/editar/', editar_reserva, name='editar_reserva'),  

    path('reservas/<int:reserva_id>/editar/', editar_reserva, name='editar_reserva'),
    path("extras/<int:reserva_id>/", agregar_extras, name="agregar_extras"),
    path("resumen/<int:reserva_id>/", resumen_reserva, name="resumen_reserva"),

    path(
        "accounts/login/",
        auth_views.LoginView.as_view(template_name="registration/login.html"),
        name="login",
    ),

    path("accounts/logout/", logout_view, name="logout"),

    path("accounts/register/", register, name="register"),

    path(
        "accounts/password_reset/",
        auth_views.PasswordResetView.as_view(
            template_name="registration/password_reset_form.html"
        ),
        name="password_reset",
    ),
    path(
        "accounts/password_reset/done/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="registration/password_reset_done.html"
        ),
        name="password_reset_done",
    ),
    path(
        "accounts/reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="registration/password_reset_confirm.html"
        ),
        name="password_reset_confirm",
    ),
    path(
        "accounts/reset/done/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="registration/password_reset_complete.html"
        ),
        name="password_reset_complete",
    ),
]
