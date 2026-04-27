from fastapi import FastAPI

app = FastAPI() # Instancia da aplicação FastAPI

@app.get("/")
def index():
    return {"message": "Hello, World!"} # Rota raiz que retorna uma mensagem de boas-vindas