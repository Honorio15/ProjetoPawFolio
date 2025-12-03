from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import json
import os

app = Flask(__name__)
CORS(app)  # Permite requests do Django

# Base de conhecimento do FAQ - em português
faq_data = [
    {"pergunta": "Quais serviços vocês oferecem?", "resposta": "Oferecemos banho, tosa, hidratação, consultoria veterinária e hospedagem para pets."},
    {"pergunta": "Quanto custa um banho?", "resposta": "O banho custa a partir de R$ 30,00 para pets pequenos, R$ 45,00 para médios e R$ 60,00 para grandes."},
    {"pergunta": "Preciso agendar com antecedência?", "resposta": "Recomendamos agendar com 24h de antecedência para garantir o horário desejado."},
    {"pergunta": "Vocês atendem fins de semana?", "resposta": "Sim, atendemos sábados das 8h às 18h e domingos das 9h às 16h."},
    {"pergunta": "Quais formas de pagamento?", "resposta": "Aceitamos cartão de crédito/débito, dinheiro, PIX e transferência bancária."},
    {"pergunta": "Preciso levar algo no dia do banho?", "resposta": "Recomendamos levar a carteirinha de vacinação e, se necessário, algum produto de uso específico do seu pet."},
    {"pergunta": "Quanto tempo dura um banho e tosa?", "resposta": "Em média, o serviço completo leva de 2 a 3 horas, dependendo do porte e do comportamento do pet."},
    {"pergunta": "Vocês dão desconto para múltiplos pets?", "resposta": "Sim, oferecemos 15% de desconto a partir do segundo pet da mesma família."},
    {"pergunta": "Atendem animais agressivos?", "resposta": "Sim, temos profissionais treinados e tomamos todos os cuidados de segurança necessários."},
    {"pergunta": "O que fazer se precisar cancelar?", "resposta": "Pedimos que cancele com pelo menos 4h de antecedência pelo sistema ou telefone."}
]

# Pré-processa as perguntas
perguntas = [item["pergunta"] for item in faq_data]
respostas = [item["resposta"] for item in faq_data]

# Cria o vetorizador TF-IDF
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(perguntas)

def encontrar_resposta(pergunta_usuario):
    # Transforma a pergunta do usuário
    pergunta_vetor = vectorizer.transform([pergunta_usuario])
    
    # Calcula similaridade com todas as perguntas
    similaridades = cosine_similarity(pergunta_vetor, X)
    
    # Encontra a pergunta mais similar
    indice_melhor = similaridades.argmax()
    similaridade_max = similaridades[0, indice_melhor]
    
    print(f"Pergunta: {pergunta_usuario}")
    print(f"Melhor match: {perguntas[indice_melhor]}")
    print(f"Similaridade: {similaridade_max:.2f}")
    
    # Se a similaridade for baixa, retorna resposta padrão
    if similaridade_max < 0.3:
        return "Desculpe, não entendi completamente. Pode reformular sua pergunta? Você pode perguntar sobre nossos serviços, preços, horários de funcionamento ou formas de pagamento."
    
    return respostas[indice_melhor]

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        pergunta = data.get('pergunta', '')
        
        if not pergunta:
            return jsonify({'resposta': 'Por favor, faça uma pergunta.'})
        
        resposta = encontrar_resposta(pergunta)
        return jsonify({'resposta': resposta})
    
    except Exception as e:
        return jsonify({'resposta': f'Erro no processamento: {str(e)}'})

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'Chatbot funcionando!'})

@app.route('/')
def home():
    return "Chatbot FAQ do PawFolio está rodando! Use /chat para fazer perguntas."

if __name__ == '__main__':
    print("Iniciando Chatbot FAQ PawFolio...")
    print("Disponível em: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)