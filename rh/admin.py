from django.contrib import admin
from .models import Funcionarios

@admin.register(Funcionarios)
class FuncionariosAdmin(admin.ModelAdmin)
list_display =('nome' ,'cpf' ,'data_admissao','data_nascimento' ,'funcao','departamento','status' )





    