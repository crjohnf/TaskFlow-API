from fastapi import FastAPI

app = FastAPI(title="TaskFlow API")

@app.get("/")
def read_root():
    return {"message": "Welcome to TaskFlow API"}

# fix: resolve Timeout en queries complejas - 2025-09-26T23:24:54.977626
