from django.urls import path
from . import views

urlpatterns = [
    path('cadastrar/', views.cadastrar, name='cadastrar_matricula'),
    path('pesquisar/',views.pesquisar,name='pesquisar_matricula'),
    path('editar/<int:id>/',views.editar,name='editar_matricula'),
]