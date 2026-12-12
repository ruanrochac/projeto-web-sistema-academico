from django.shortcuts import get_object_or_404, render, redirect
from .models import Livro

# Create your views here.

def cadastrar(request):

    if request.method == 'POST':
        isbn=request.POST['isbn']
        titulo=request.POST['titulo']
        autor=request.POST['autor']
        editora=request.POST['editora']
        ano=request.POST['ano']
        idioma=request.POST['idioma']
        genero=request.POST['genero']

        livro = Livro(
            isbn=isbn,
            titulo=titulo,
            autor=autor,
            editora=editora,
            ano=ano,
            idioma=idioma,
            genero=genero
        )
        livro.save()
    return render(request,'livro/cadastrar.html')

def pesquisar(request):
    if request.method == 'GET':
        titulo=request.GET.get('titulo','')
        livro = Livro.objects.filter(titulo__icontains=titulo)

        return render(request,'livro/pesquisar.html',
                      {'livro':livro})

def editar(request,id):
    livro=get_object_or_404(Livro,id=id)
    if request.method=='POST':
        livro.isbn=request.POST.get('isbn')
        livro.titulo=request.POST.get('titulo')
        livro.autor=request.POST.get('autor')
        livro.editora=request.POST.get('editora')
        livro.ano=request.POST.get('ano')
        livro.idioma=request.POST.get('idioma')
        livro.genero=request.POST.get('genero')
        livro.save()

        return redirect('pesquisar_livro')

    return render(request,'livro/editar.html',
                  {'livro':livro})

def excluir(request,id):
    livro=get_object_or_404(Livro,id=id)
    if request.method=='POST':
        livro.delete()
        return redirect('pesquisar_aluno')
    
    return render(request,'livro/excluir.html',
                  {'livro':livro})