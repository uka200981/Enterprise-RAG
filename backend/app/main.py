from fastapi import FastAPI

app = FastAPI(title="My Backend")


@app.get("/")
def read_root():
    return {"status": "running"}
