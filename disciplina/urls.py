from django.urls import path
from . import views

urlpatterns = [
    path('cadastrar/', views.cadastrar, name='cadastrar_disciplina'),
    path('pesquisar/',views.pesquisar,name='pesquisar_disciplina'),
    path('editar/<int:id>/',views.editar,name='editar_disciplina'),
    path('excluir/<int:id>',views.excluir,name='excluir_disciplina'),
]