from django.db import models

# Create your models here.

class Livro(models.Model):

    isbn = models.CharField(max_length=13)
    titulo = models.TextField(max_length=100)
    autor = models.TextField(max_length=100)
    editora = models.TextField(max_length=200)
    ano = models.IntegerField(max_length=4)
    idioma = models.TextField(max_length=50)
    genero = models.TextField(max_length=50)

    def __str__ (self):
        return self.titulo