from cryptography.fernet import Fernet
import os

def carregar_chave():
    return open("chave.key", "rb").read()

def descriptografar_arquivo(caminho_arquivo, chave):
    f = Fernet(chave)
    with open(caminho_arquivo, "rb") as arquivo:
        dados_criptografados = arquivo.read()
    dados_descriptografados = f.decrypt(dados_criptografados)
    with open(caminho_arquivo, "wb") as arquivo:
        arquivo.write(dados_descriptografados)

def encontrar_arquivos(diretorio):
    arquivos_para_descriptografar = []
    for raiz, _, arquivos in os.walk(diretorio):
        for arquivo in arquivos:
            caminho = os.path.join(raiz, arquivo)
            if arquivo != "TEste.py" and arquivo != "chave.key":
                arquivos_para_descriptografar.append(caminho)
    return arquivos_para_descriptografar

def main():
    chave = carregar_chave()
    arquivos_para_descriptografar = encontrar_arquivos("test_files")
    for arquivo in arquivos_para_descriptografar:
        descriptografar_arquivo(arquivo, chave)
    print("Todos os arquivos foram descriptografados com sucesso.")

if __name__ == "__main__":
    main()