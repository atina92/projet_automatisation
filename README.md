# Agent Financier IA — Projet de fin de TP CHRISTINA LOPES

Agent conversationnel LangChain avec outils financiers, interface Streamlit et API REST.

## Prérequis

- Python 3.12+
- Clés API : OpenAI et Tavily

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

Copie `.env.example` en `.env` et renseigne tes clés :

```bash
cp .env.example .env
```

```
OPENAI_API_KEY=sk-proj-...
TAVILY_API_KEY=tvly-...
```

## Lancer le projet

### Terminal interactif (main.py)

```bash
python main.py
```

Scénarios disponibles dans le menu :

| Choix | Scénario | Partie testée |
|-------|----------|---------------|
| 1 | Consultation base de données | A1 – SQLite |
| 2 | Cours boursiers AAPL + BTC | A2 – yfinance |
| 3 | Calculs TVA + marge | Calculs |
| 4 | Conversion de devises | API publique |
| 5 | Calcul de prêt + intérêts | Calculs |
| 6 | Recommandation produits | Recommandation |
| 7 | Analyse de texte | Texte |
| 8 | Analyse financière multi-outils | Multi-outils |
| 9 | Portefeuille boursier | B1 – Portefeuille |
| 10 | Calcul Python complexe | B2 – PythonREPL |
| a3 | Actualités financières web | A3 – TavilySearch |
| c2 | Démonstration mémoire (3 questions) | C2 – Mémoire |

### Interface web Streamlit (C1)

```bash
streamlit run app.py
```

Ouvre automatiquement `http://localhost:8501`

### API REST FastAPI (D1)

```bash
uvicorn api:app --reload
```

- Documentation interactive : `http://localhost:8000/docs`
- Endpoint principal : `POST http://localhost:8000/api/agent/query`

Exemple de requête :

```powershell
Invoke-WebRequest -Uri "http://localhost:8000/api/agent/query" `
  -Method POST `
  -ContentType "application/json" `
  -Body '{"question": "Donne-moi les infos du client Marie Dupont"}'
```

Réponse JSON :

```json
{
  "question": "Donne-moi les infos du client Marie Dupont",
  "reponse": "Client : Marie Dupont | Solde : 15420.50 € | Type : Premium",
  "statut": "ok"
}
```

## Structure du projet

```
projet automatisation/
├── agent.py          # Agent LangChain + liste des outils
├── main.py           # Menu interactif en terminal
├── app.py            # Interface Streamlit (C1)
├── api.py            # API REST FastAPI (D1)
├── init_db.py        # Initialisation base de données SQLite
├── database.db       # Base de données SQLite (générée automatiquement)
├── requirements.txt
├── .env.example
└── tools/
    ├── database.py       # A1 – Recherche clients/produits (SQLite)
    ├── finance.py        # A2 – Cours boursiers réels (yfinance)
    ├── portefeuille.py   # B1 – Calcul de portefeuille
    ├── calculs.py        # Calculs financiers (TVA, intérêts, marge, prêt)
    ├── api_publique.py   # Conversion de devises
    ├── recommandation.py # Recommandation de produits
    └── text.py           # Traitement de texte
```

## Parties implémentées

| Partie | Description | Points |
|--------|-------------|--------|
| A1 | Base de données SQLite | 2 pts |
| A2 | Cours boursiers réels (yfinance) | 2 pts |
| A3 | Recherche web (TavilySearch) | 2 pts |
| B1 | Calcul de portefeuille boursier | 2 pts |
| B2 | PythonREPLTool | 4 pts |
| C1 | Interface Streamlit | 2 pts |
| C2 | Mémoire conversationnelle | 2 pts |
| D1 | API REST FastAPI | 4 pts |
| **TOTAL** | | **20 pts** |
