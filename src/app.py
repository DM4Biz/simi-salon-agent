from fastapi import FastAPI

app = FastAPI(title="Simi's Salon Agent - Demo")

@app.get("/")
def home():
    return {"message": "Simi's Salon Agent is running!"}
