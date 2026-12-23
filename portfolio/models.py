from django.db import models

# Create your models here.

class Habilidade(models.Model):
    nome = models.CharField(max_length=128)

    def __str__(self):
        return self.nome

class Projeto(models.Model):
    titulo = models.CharField(max_length=128)
    descricao = models.TextField()
    tecnologias = models.CharField(max_length=160)
    link = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.titulo