from django.shortcuts import get_object_or_404, redirect, render
from .models import Professor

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
        especializacao=request.POST['especializacao']

    
        professor = Professor(
                
            nome=nome,
            idade=idade,
            email=email,
            telefone=telefone,
            endereco=endereco,
            especializacao=especializacao
        )
    
        professor.save()
    
    return render(request,"professor/cadastrar.html")

def pesquisar(request):

    if request.method == 'GET':
        nome = request.GET.get('nome','')
        professor = Professor.objects.filter(nome__icontains =  nome)

        return render(request,'professor/pesquisar.html',
                      {'professor':professor})

def editar(request,id):
    professor = get_object_or_404(Professor,id=id)
    if request.method == 'POST':
        professor.nome = request.POST.get('nome')
        professor.idade = request.POST.get('idade')
        professor.email = request.POST.get('email')
        professor.telefone = request.POST.get('telefone')
        professor.endereco = request.POST.get('endereco')
        professor.especializacao = request.POST.get('especializacao')
        professor.save()

        return redirect('pesquisar_professor')
    
    return render(request,'professor/editar.html',
                  {'professor': professor})

def excluir(request,id):
    professor = get_object_or_404(Professor,id=id)
    if request.method == 'POST':
        professor.delete()
        return redirect('pesquisar_professor')

    return render(request,'professor/excluir.html',
                  {'professor':professor})
    
        