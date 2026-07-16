import os
import requests
from datetime import datetime

# 1. Dados do usuário
nome_usuario = input("Digite seu nome: ").strip().capitalize()
print(f"\n👋 Olá, {nome_usuario}! Vamos gerar imagens com IA 🎨\n")

# 2. Configurações da imagem
prompt = input("Digite a descrição da imagem: ")
qtd_imagens = int(input("Quantas imagens deseja gerar? "))

# 3. Cria a pasta para salvar
os.makedirs("imagens", exist_ok=True)

# 4. Gera cada imagem
for indice in range(1, qtd_imagens + 1):
    print(f"\n🔄 Gerando imagem {indice} de {qtd_imagens}...")
    
    try:
        # Constrói o link direto da imagem (sem chave, sem bloqueios)
        prompt_formatado = prompt.replace(" ", "%20")
        url = f"https://image.pollinations.ai/prompt/{prompt_formatado}?width=1024&height=1024&nologo=true"
        
        # Baixa a imagem
        resposta = requests.get(url, timeout=180)
        
        if resposta.status_code != 200:
            print(f"❌ Erro: Não foi possível gerar a imagem. Código: {resposta.status_code}")
            continue

        # Salva no computador
        nome_arquivo = f"{nome_usuario.lower()}_{indice}.png"
        caminho_completo = os.path.join("imagens", nome_arquivo)
        
        with open(caminho_completo, "wb") as arquivo:
            arquivo.write(resposta.content)
        
        print(f"✅ Imagem salva com sucesso: {caminho_completo}")

        # Registra no histórico
        data_hora = datetime.now().strftime("%d/%m/%Y %H:%M")
        with open("historico.txt", "a", encoding="utf-8") as historico:
            historico.write(f"""
{data_hora}
Usuário: {nome_usuario}
Descrição: {prompt}
Arquivo: {caminho_completo}
----------------------------------------
""")

    except Exception as erro:
        print(f"❌ Falha: {str(erro)}")

print(f"\n🎉 Concluído! Todas as imagens estão na pasta 'imagens'.")