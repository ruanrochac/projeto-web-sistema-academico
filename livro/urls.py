from django.urls import path
from . import views

urlpatterns = [

    path('cadastrar/',views.cadastrar,name='cadastrar_livro'),
    path('pesquisar/',views.pesquisar,name='pesquisar_livro'),
    path('editar/<int:id>',views.editar,name='editar_livro'),
    path('excluir/<int:id>',views.excluir,name='excluir_livro'),

]
