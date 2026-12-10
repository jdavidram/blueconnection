from fastapi import FastAPI

app = FastAPI()
app.title = "Minería Circular"
app.description = "App de Minería Circular"
app.version = "1.0.0"

@app.get("/rcd", tags=["Residuos"])
def root():
    return "Función para identificar gestores de RCD cercanos a tu proyecto/obra"
