# D1 – API REST avec FastAPI
#
# Expose l'agent via une API HTTP.
# Lancement : uvicorn api:app --reload
#
# Endpoint principal :
#   POST /api/agent/query
#   Body : { "question": "Quels sont mes actifs les plus risqués ?" }
#   Réponse : { "question": "...", "reponse": "...", "statut": "ok" }

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agent import creer_agent

# ── Initialisation de l'application et de l'agent ────────────────────────────
app = FastAPI(
    title="Agent Financier API",
    description="API REST pour interroger l'agent financier IA",
    version="1.0.0"
)

# L'agent est créé une seule fois au démarrage du serveur (pas à chaque requête)
agent = creer_agent()


# ── Schéma de la requête (ce que le client envoie) ───────────────────────────
class QueryRequest(BaseModel):
    question: str


# ── Schéma de la réponse (ce que l'API retourne) ─────────────────────────────
class QueryResponse(BaseModel):
    question: str
    reponse: str
    statut: str


# ── Endpoint principal ───────────────────────────────────────────────────────
@app.post("/api/agent/query", response_model=QueryResponse)
def query_agent(request: QueryRequest):
    """
    Envoie une question à l'agent et retourne sa réponse en JSON.
    """
    if not request.question.strip():
        raise HTTPException(status_code=400, detail="La question ne peut pas être vide.")

    result = agent.invoke({"input": request.question})

    return QueryResponse(
        question=request.question,
        reponse=result["output"],
        statut="ok"
    )


# ── Endpoint de santé (vérifie que l'API tourne) ─────────────────────────────
@app.get("/health")
def health_check():
    """Vérifie que l'API est opérationnelle."""
    return {"statut": "ok", "message": "Agent financier opérationnel"}
