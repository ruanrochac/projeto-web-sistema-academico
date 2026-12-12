from django.shortcuts import get_object_or_404, render, redirect
from .models import Aluno

# Create your views here.

def index(request):
    return render(request,'index.html')

def cadastrar(request):
    
    if request.method == 'POST':
        nome=request.POST['nome']
        idade=request.POST['idade']
        email=request.POST['email']
        telefone=request.POST['telefone']
        endereco=request.POST['endereco']

        aluno = Aluno(
            nome=nome,
            idade=idade,
            email=email,
            telefone=telefone,
            endereco=endereco
        )

        aluno.save()

    return render(request,"aluno/cadastrar.html")

def pesquisar(request):

    if request.method == 'GET':
        nome = request.GET.get('nome','')
        aluno = Aluno.objects.filter(nome__icontains =  nome)

        return render(request,'aluno/pesquisar.html',
                      {'aluno':aluno})

def editar(request,id):
    aluno = get_object_or_404(Aluno,id=id)
    if request.method == 'POST':
        aluno.nome = request.POST.get('nome')
        aluno.idade = request.POST.get('idade')
        aluno.email = request.POST.get('email')
        aluno.telefone = request.POST.get('telefone')
        aluno.endereco = request.POST.get('endereco')
        aluno.save()

        return redirect('pesquisar_aluno')
    
    return render(request,'aluno/editar.html',
                  {'aluno': aluno})


def excluir(request,id):
    aluno = get_object_or_404(Aluno,id=id)
    if request.method == 'POST':
        aluno.delete()
        return redirect('pesquisar_aluno')

    return render(request,'aluno/excluir.html',
                  {'aluno':aluno})


