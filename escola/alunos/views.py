from django.shortcuts import render

# Create your views here.

from .models import Aluno

def listar_alunos(request):
    alunos = Aluno.object.all() #busca no banco
    return render(request, 'alunos/lista.html',{'alunos':alunos})