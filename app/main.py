from fastapi import FastAPI

app = FastAPI(title = "Library Management")

@app.get("/")
def health_check():
    return {"mssg": "ok"}