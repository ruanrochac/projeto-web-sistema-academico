from django.shortcuts import render, redirect
from aluno.models import Aluno
from .models import Matricula

# Create your views here.

def cadastrar(request):
    if request.method == 'POST':

        Matricula.objects.create(
            aluno_id=request.POST['aluno_id'],
            numero=request.POST['numero'],
            curso=request.POST['curso'],
            situacao=request.POST['situacao']
        )
        return redirect('cadastrar_matricula')

    alunos = Aluno.objects.all()
    return render(
        request,
        'matricula/cadastrar.html',
        {'alunos': alunos}
    )

def pesquisar(request):

    if request.method == 'GET':
        numero = request.GET.get('numero','')
        matricula = Matricula.objects.filter(numero__icontains =  numero) | Matricula.objects.filter(aluno__nome__icontains=numero)

        return render(request,'matricula/pesquisar.html',
                      {'matricula':matricula})

def editar(request, id):
    matricula = Matricula.objects.get(id=id)

    if request.method == 'POST':
        matricula.numero = request.POST['numero']
        matricula.curso = request.POST['curso']
        matricula.situacao = request.POST['situacao']
        matricula.save()

        return redirect('pesquisar_matricula')

    alunos = Aluno.objects.all()

    return render(
        request,
        'matricula/editar.html',
        {'matricula': matricula, 'alunos': alunos}
    )
