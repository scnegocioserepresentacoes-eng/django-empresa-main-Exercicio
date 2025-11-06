from django.db import models

# Create your models here.
class Funcionarios(models.Model):
    nome = models.CharField(max_length=200, null=True, blank=True)
    cpf = models.CharField(max_length=15, null=True, blank=True)
    data_admissao = models.DateField()
    data_nascimento = models.DateField(null=True, blank=True)
    funcao = models.CharField(max_length=200, null=True, blank=True)
    departamento = models.CharField(max_length=200, null=True, blank=True)
    status = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Funcionario'
        verbose_name_plural = 'Funcionarios'
        
    def __str__(self):
        return self.nome
