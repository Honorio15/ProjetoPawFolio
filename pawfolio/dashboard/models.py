from django.db import models

class Metricas(models.Model):
    data = models.DateField(auto_now_add=True)
    acessos = models.IntegerField(default=0)
    agendamentos = models.IntegerField(default=0)
    servico_mais_procurado = models.CharField(max_length=100)
    temperatura_media = models.FloatField(default=0)
    
    def __str__(self):
        return f"Métricas {self.data}"