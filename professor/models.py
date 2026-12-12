from django.db import models

# Create your models here.

class Professor(models.Model):
    
    nome = models.CharField(max_length=100)
    idade = models.IntegerField()
    email = models.EmailField()
    telefone = models.TextField(max_length=20)
    endereco = models.TextField(max_length=200)
    especializacao = models.TextField(max_length=30)

    def __str__(self):
        return self.nome
