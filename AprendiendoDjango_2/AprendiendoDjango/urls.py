"""
URL configuration for AprendiendoDjango project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path


#Importar app con mis vistas
from MiApp import views
#import MiApp.views #tabmien se puede asi: path('',miapp.views.index, name= "index"),

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index, name= "index"),
    path('inicio/',views.index, name= "inicio"),
    path('imagenes/', views.imagenes, name="imagenes"),
    #path('pagina/', views.pagina, name="pagina"),
    path('pagina/<int:redirigir>', views.pagina, name="pagina"),
    path('contacto/', views.contacto, name="Contacto"),
    path('contacto/<str:nombre>', views.contacto, name="Contacto"),
    path('contacto/<str:nombre>/<str:apellido>', views.contacto, name="Contacto"),
    path('jugadores/', views.jugadores, name='jugadores'),
    path('estadios/', views.estadios, name='estadios'),
    path('momentos/', views.momentos, name='momentos'),
    path('borrar-articulo/<int:id>', views.borrar_articulo, name="borrar"),
    path('save-article/', views.save_article, name="save"),
    path('comentarios/', views.create_article, name="comentarios"),
    path("pagina/", views.fase_grupos, name="pagina")

]
