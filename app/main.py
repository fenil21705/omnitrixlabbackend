from fastapi import FastAPI
from app.routes import aliens, similarity, projection, powers, clustering
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI(title="Omnitrix Lab API")

@app.get("/")
def read_root():
    return {"status": "ok", "message": "Omnitrix API is running"}

# ✅ CORS CONFIG
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow ALL origins
    allow_credentials=False, # No cookies needed for this public API
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(aliens.router)
app.include_router(similarity.router)
app.include_router(projection.router)
app.include_router(powers.router)
app.include_router(clustering.router)
