# organizer.py - Organizador inteligente de arquivos
# Ideia: em vez de organizar só pela extensão (.pdf, .jpg),
# ele também lê o NOME do arquivo pra decidir onde colocar.
# Ex: "planilha_custos.pdf" vai pra Planilhas/, não pra Documentos/

import os
import shutil
import json
from datetime import datetime

# --- CATEGORIAS ---
# Cada categoria tem as extensões e palavras que ajudam a identificar
# Se o nome do arquivo tem "relatorio" ou "contrato", provavelmente é um documento
# Se tem "foto" ou "screenshot", provavelmente é uma imagem
# E assim vai...

categorias = {
    "Documentos": {
        "extensoes": [".pdf", ".doc", ".docx", ".txt", ".odt"],
        "palavras": ["relatorio", "contrato", "documento", "nota", "certificado", "curriculo", "manual", "ata"]
    },
    "Planilhas": {
        "extensoes": [".xls", ".xlsx", ".csv", ".ods"],
        "palavras": ["planilha", "tabela", "dados", "financeiro", "orcamento", "controle", "estoque"]
    },
    "Imagens": {
        "extensoes": [".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp", ".bmp"],
        "palavras": ["foto", "image", "img", "screenshot", "captura", "print", "banner", "wallpaper"]
    },
    "Videos": {
        "extensoes": [".mp4", ".avi", ".mkv", ".mov", ".wmv"],
        "palavras": ["video", "aula", "tutorial", "gravacao", "clip"]
    },
    "Audio": {
        "extensoes": [".mp3", ".wav", ".flac", ".ogg", ".aac"],
        "palavras": ["musica", "audio", "podcast", "som"]
    },
    "Codigo": {
        "extensoes": [".py", ".js", ".ts", ".html", ".css", ".java", ".cpp", ".php"],
        "palavras": ["script", "codigo", "code", "teste", "api", "bot", "app"]
    },
    "Compactados": {
        "extensoes": [".zip", ".rar", ".7z", ".tar", ".gz"],
        "palavras": ["backup", "compactado", "pacote"]
    },
    "Apresentacoes": {
        "extensoes": [".ppt", ".pptx", ".odp"],
        "palavras": ["apresentacao", "slide", "palestra", "treinamento"]
    },
    "Instaladores": {
        "extensoes": [".exe", ".msi", ".deb", ".apk"],
        "palavras": ["setup", "install", "instalador", "driver"]
    }
}


# --- FUNÇÕES ---

def limpar_nome(texto):
    """Pega o nome do arquivo e deixa tudo minúsculo, sem acento, sem separador.
    Retorna uma lista de palavras.
    Ex: "Relatório_Financeiro-2026.pdf" -> ["relatorio", "financeiro", "2026"]
    """
    # tira a extensão (.pdf, .jpg, etc)
    sem_extensao = os.path.splitext(texto)[0]

    # deixa tudo minúsculo
    sem_extensao = sem_extensao.lower()

    # troca acentos comuns (bem simples, sem biblioteca)
    trocas = {
        "á": "a", "à": "a", "ã": "a", "â": "a",
        "é": "e", "ê": "e", "í": "i",
        "ó": "o", "ô": "o", "õ": "o",
        "ú": "u", "ç": "c"
    }
    for acentuado, limpo in trocas.items():
        sem_extensao = sem_extensao.replace(acentuado, limpo)

    # troca separadores (_-. etc) por espaço e divide em palavras
    for sep in ["_", "-", ".", "(", ")", "[", "]"]:
        sem_extensao = sem_extensao.replace(sep, " ")

    palavras = sem_extensao.split()
    return palavras


def descobrir_categoria(nome_arquivo):
    """Essa é a parte 'inteligente' do projeto.
    Olha a extensão E o nome do arquivo pra decidir a categoria.

    Como funciona:
    - Cada categoria recebe pontos
    - Se a extensão bate = +3 pontos (extensão é forte)
    - Se uma palavra do nome bate = +1 ponto
    - A categoria com mais pontos ganha
    """
    extensao = os.path.splitext(nome_arquivo)[1].lower()
    palavras_do_nome = limpar_nome(nome_arquivo)

    melhor_categoria = "Outros"
    maior_pontos = 0

    for nome_cat, config in categorias.items():
        pontos = 0

        # extensão bate? +3 pontos
        if extensao in config["extensoes"]:
            pontos += 3

        # alguma palavra do nome bate com as palavras-chave? +1 cada
        for palavra_chave in config["palavras"]:
            for palavra_nome in palavras_do_nome:
                if palavra_chave in palavra_nome or palavra_nome in palavra_chave:
                    pontos += 1

        # essa categoria pontuou mais que as outras?
        if pontos > maior_pontos:
            maior_pontos = pontos
            melhor_categoria = nome_cat

    return melhor_categoria


def organizar_pasta(caminho, executar=False):
    """Função principal. Escaneia a pasta, classifica cada arquivo e organiza.
    Por padrão roda em modo simulação (não move nada, só mostra o que faria).
    Pra mover de verdade, passa executar=True
    """
    # confere se a pasta existe
    if not os.path.isdir(caminho):
        print(f"❌ Pasta não encontrada: {caminho}")
        return

    # lista só os arquivos (ignora pastas e arquivos ocultos)
    arquivos = []
    for item in os.listdir(caminho):
        if os.path.isfile(os.path.join(caminho, item)) and not item.startswith("."):
            arquivos.append(item)

    if len(arquivos) == 0:
        print("📂 Pasta vazia, nada pra organizar!")
        return

    # cabeçalho bonitinho
    print()
    print("=" * 50)
    print("🤖 SMART FILE ORGANIZER")
    print("=" * 50)
    print(f"📂 Pasta: {caminho}")
    print(f"📄 Arquivos: {len(arquivos)}")
    if executar:
        print("⚙️  Modo: 🚀 Executando pra valer!")
    else:
        print("⚙️  Modo: 🔍 Simulação (nada será movido)")
    print("-" * 50)

    # guarda o resultado pra gerar o relatório depois
    resultado = []
    contagem = {}

    for arquivo in arquivos:
        # aqui rola a "IA" - classifica o arquivo
        categoria = descobrir_categoria(arquivo)

        print(f"  📄 {arquivo}")
        print(f"     → 📁 {categoria}/")

        # conta quantos arquivos em cada categoria
        if categoria in contagem:
            contagem[categoria] += 1
        else:
            contagem[categoria] = 1

        # salva no resultado
        resultado.append({"arquivo": arquivo, "categoria": categoria})

        # se é pra executar de verdade, move o arquivo
        if executar:
            pasta_destino = os.path.join(caminho, categoria)
            os.makedirs(pasta_destino, exist_ok=True)  # cria a pasta se não existir
            shutil.move(
                os.path.join(caminho, arquivo),
                os.path.join(pasta_destino, arquivo)
            )

    # resumo com barrinhas visuais
    print()
    print("-" * 50)
    print("📊 RESUMO:")
    print("-" * 50)

    # ordena do maior pro menor
    contagem_ordenada = sorted(contagem.items(), key=lambda x: x[1], reverse=True)
    for cat, qtd in contagem_ordenada:
        barra = "█" * qtd
        print(f"  {cat:.<20} {qtd:>3} {barra}")

    print("-" * 50)
    if executar:
        print("✅ Organização concluída!")
    else:
        print("ℹ️  Simulação! Pra mover de verdade, rode com --executar")
    print("=" * 50)

    # salva relatório em json
    relatorio = {
        "data": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "pasta": caminho,
        "total": len(arquivos),
        "arquivos": resultado,
        "resumo": contagem
    }
    with open("relatorio.json", "w", encoding="utf-8") as f:
        json.dump(relatorio, f, ensure_ascii=False, indent=2)
    print(f"📋 Relatório salvo em: relatorio.json")


# --- RODA O PROGRAMA ---

if __name__ == "__main__":
    import sys

    # pega a pasta como argumento ou usa a pasta atual
    if len(sys.argv) > 1:
        pasta = sys.argv[1]
    else:
        pasta = "."

    # verifica se tem --executar nos argumentos
    modo_real = "--executar" in sys.argv

    organizar_pasta(pasta, executar=modo_real)