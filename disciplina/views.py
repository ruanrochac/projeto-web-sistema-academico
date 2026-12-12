from django.shortcuts import render, redirect
from professor.models import Professor
from .models import Disciplina

# Create your views here.

def cadastrar(request):
    if request.method == 'POST':
        Disciplina.objects.create(
            professor_id=request.POST['professor_id'],
            nome=request.POST['nome'],
            codigo=request.POST['codigo'],
            carga_horaria=request.POST['carga_horaria'],
            periodo=request.POST['periodo'],
            tipo=request.POST['tipo']
        )
        return redirect('cadastrar_disciplina')

    professor = Professor.objects.all()
    return render(
        request,'disciplina/cadastrar.html',
        {'professor':professor}
    )

def pesquisar(request):

    if request.method == 'GET':
        nome = request.GET.get('nome','')
        disciplina = Disciplina.objects.filter(nome__icontains =  nome)

        return render(request,'disciplina/pesquisar.html',
                      {'disciplina':disciplina})

def editar(request, id):
    disciplina = Disciplina.objects.get(id=id)

    if request.method == 'POST':
        disciplina.nome = request.POST['nome']
        disciplina.codigo = request.POST['codigo']
        disciplina.carga_horaria = request.POST['carga_horaria']
        disciplina.periodo = request.POST['periodo']
        disciplina.tipo = request.POST['tipo']
        disciplina.save()

        return redirect('pesquisar_disciplina')

    professor = Professor.objects.all()

    return render(
        request,
        'disciplina/editar.html',
        {'disciplina': disciplina, 'professor': professor}
    )

def excluir(request, id):
    disciplina = Disciplina.objects.get(id=id)

    if request.method == 'POST':
        disciplina.delete()
        return redirect('pesquisar_disciplina')

    return render(request, 'disciplina/excluir.html', 
                  {'disciplina': disciplina})