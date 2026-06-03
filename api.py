
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def pagina_inicial():
    return {"status": "API da Isy.One Rodando"}

@app.post("/executar-script")
def rodar_script(nome_do_script: str):
    
    return {
        "script": nome_do_script,
        "status": "Executado com sucesso pelo suporte"
    }