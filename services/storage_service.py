import os

BASE_PATH = "storage/produtos"

def salvar_imagem(arquivo):
    os.makedirs(BASE_PATH, exist_ok=True)
    path = os.path.join(BASE_PATH, arquivo.name)

    with open(path, "wb") as f:
        f.write(arquivo.getbuffer())

    return path