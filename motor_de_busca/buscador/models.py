from django.db import models

class Produto(models.Model):
    nome = models.CharField(max_length=255)
    descricao = models.TextField()
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    categoria = models.CharField(max_length=100)
    acessivel_para_idosos = models.BooleanField(default=False)
    imagem = models.ImageField(upload_to='produtos/', null=True, blank=True)


