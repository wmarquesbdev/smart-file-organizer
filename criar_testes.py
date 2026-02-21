# criar_testes.py - Cria arquivos de exemplo pra testar o organizador
# Roda esse script primeiro, depois roda o organizer.py na pasta test_files

import os

pasta = "test_files"
os.makedirs(pasta, exist_ok=True)

# nomes realistas de arquivos que alguém teria no PC
arquivos = [
    # documentos
    "relatorio_financeiro_2026.pdf",
    "contrato_fornecedor.docx",
    "ata_reuniao_janeiro.txt",
    "manual_equipamento.pdf",
    "curriculo_william.pdf",

    # planilhas
    "controle_estoque_graos.xlsx",
    "orcamento_anual.csv",
    "dados_producao_suinos.xlsx",
    "planilha_custos.xls",

    # imagens
    "foto_lavoura_soja.jpg",
    "screenshot_sistema.png",
    "banner_evento.png",
    "IMG_20260221_143022.jpg",
    "wallpaper_natureza.webp",

    # código
    "script_backup.py",
    "api_consulta.js",
    "teste_unitario.ts",
    "bot_telegram.py",

    # vídeos e áudio
    "tutorial_plantio.mp4",
    "aula_python.mkv",
    "podcast_agro.mp3",
    "gravacao_reuniao.wav",

    # compactados
    "backup_sistema_2026.zip",
    "pacote_fontes.rar",

    # instaladores
    "setup_vscode.exe",
    "driver_impressora.msi",

    # apresentações
    "apresentacao_resultados.pptx",
    "treinamento_seguranca.ppt",

    # sem categoria clara
    "notas_rapidas.md",
    "config.yml",
    "arquivo_misterioso.dat",
]

# cria cada arquivo (vazio, só pra ter o nome)
for nome in arquivos:
    with open(os.path.join(pasta, nome), "w") as f:
        f.write("")

print(f"✅ {len(arquivos)} arquivos criados em '{pasta}/'")
print("Agora rode: python organizer.py test_files")