from django.urls import path
from . import views

urlpatterns = [

    path('cadastrar/',views.cadastrar,name='cadastrar_aluno'),
    path('pesquisar/',views.pesquisar,name='pesquisar_aluno'),
    path('editar/<int:id>',views.editar,name='editar_aluno'),
    path('excluir/<int:id>',views.excluir,name='excluir_aluno'),

]
