from django.db import models
from professor.models import Professor

# Create your models here.

class Disciplina(models.Model):

    professor = models.OneToOneField(Professor, on_delete=models.SET_NULL, null=True)

    nome=models.CharField(max_length=100)
    codigo=models.CharField(max_length=20, unique=True)
    carga_horaria=models.IntegerField()
    periodo=models.TextField()
    tipo=models.CharField()

    def __str__(self):
        return self.nome


