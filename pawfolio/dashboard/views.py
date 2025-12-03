from django.shortcuts import render
from .models import Metricas
from datetime import date, timedelta

def dashboard(request):
    # Dados simulados - você pode conectar com modelos reais depois
    metricas = {
        'acessos_hoje': 150,
        'agendamentos_semana': 45,
        'servico_mais_popular': 'Banho e Tosa',
        'taxa_retorno': '68%',
        'temperatura_atual': 24.5,
        'umidade': 65,
    }
    
    # Gráfico de serviços mais procurados
    servicos = ['Banho', 'Tosa', 'Hidratação', 'Consulta', 'Hospedagem']
    demandas = [45, 38, 22, 15, 12]
    
    # Gráfico de acessos por dia
    dias = ['Seg', 'Ter', 'Qua', 'Qui', 'Sex', 'Sáb', 'Dom']
    acessos_dia = [120, 150, 130, 180, 200, 165, 140]
    
    context = {
        'metricas': metricas,
        'servicos': servicos,
        'demandas': demandas,
        'dias': dias,
        'acessos_dia': acessos_dia,
    }
    
    return render(request, 'dashboard/dashboard.html', context)