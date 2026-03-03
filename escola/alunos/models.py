from django.db import models

class Aluno(models.Model):
    nome = models.CharField(max_length=100)
    idade = models.IntegerField()
    matriculado = models.BooleanField(default=True)

    def __str__(self):
        return self.nome