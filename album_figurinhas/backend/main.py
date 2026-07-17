import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

# Cria a instância principal da aplicação FastAPI
app = FastAPI()

# Define os caminhos absolutos para encontrar a pasta de imagens de forma robusta
PASTA_BASE = os.path.dirname(os.path.abspath(__file__))
PASTA_IMAGENS = os.path.join(PASTA_BASE, "figurinhas")

# Configura o FastAPI para servir arquivos estáticos da pasta "figurinhas" na rota "/imgs"
app.mount("/imgs", StaticFiles(directory=PASTA_IMAGENS), name="imgs")

# Lista de figurinhas com as informações e a URL da imagem correspondente
figurinhas = [
    {
        "id": 1,
        "nome": "Alan Turing",
        "categoria": "IA",
        "imagem_url": "/imgs/01-alan-turing.jpg"
    },
    {
        "id": 2,
        "nome": "John McCarthy",
        "categoria": "IA",
        "imagem_url": "/imgs/02-john-mccarthy.jpg"
    }
]

# Define a única rota da aplicação para listar todas as figurinhas cadastradas
@app.get("/figurinhas")
def listar_figurinhas():
    # Retorna a lista de figurinhas
    return figurinhas