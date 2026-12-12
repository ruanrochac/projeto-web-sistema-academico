from django.urls import path
from . import views

urlpatterns = [

    path('cadastrar/',views.cadastrar,name='cadastrar_professor'),
    path('pesquisar/',views.pesquisar,name='pesquisar_professor'),
    path('editar/<int:id>',views.editar,name='editar_professor'),
    path('excluir/<int:id>',views.excluir,name='excluir_professor'),

]
