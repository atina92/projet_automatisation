import os
from dotenv import load_dotenv
load_dotenv()

from langchain_classic.tools import Tool, StructuredTool
from tools.database import lister_tous_les_clients, rechercher_client, rechercher_produit
from tools.recommandation import recommander_produits
from tools.text import formater_rapport, extraire_mots_cles, convertir_majuscules_minuscules, resumer_texte
from tools.finance import obtenir_cours_action, obtenir_cours_crypto
from tools.api_publique import convertir_devise, obtenir_taux_du_jour
from tools.calculs import calculer_tva, calculer_interets_composes, calculer_marge, calculer_mensualite_pret
from tools.portefeuille import calculer_portefeuille

# B2 – PythonREPLTool : exécution de code Python arbitraire
# ATTENTION SECURITE : cet outil exécute du code arbitraire.
# Ne jamais utiliser en production sans sandbox.
from langchain_experimental.tools import PythonREPLTool
_python_repl = PythonREPLTool()
_python_repl.description = (
    'Exécute du code Python pour des calculs complexes ou traitements '
    'de données non couverts par les autres outils. '
    'Entrée : code Python valide sous forme de chaîne.'
)

# A3 – Recherche web en temps réel via Tavily
from langchain_tavily import TavilySearch

_tavily = TavilySearch(max_results=3)
_tavily.name = "recherche_web"
_tavily.description = (
    "Recherche web en temps réel : actualités financières, résultats trimestriels, "
    "informations sur une entreprise, cours récents non couverts par les autres outils. "
    "Entrée : question en langage naturel, ex: 'actualités Apple aujourd\\'hui'."
)

tools = [
     
     # ── Outil 1 : Base de données ─────────────────────────────────────
    
    Tool(name='rechercher_client', func=rechercher_client,
         description='Recherche un client par nom ou ID (ex: C001). '
                     'Retourne solde, type de compte, historique achats.'),
                     
    Tool(name='rechercher_produit', func=rechercher_produit,
         description='Recherche un produit par nom ou ID. '
                     'Retourne prix HT, TVA, prix TTC, stock.'),
                     
    # ── Outil 2 : Données financières ─────────────────────────────────
    
    Tool(name='cours_action', func=obtenir_cours_action,
         description='Cours boursier d\'une action. '
                     'Entrée : symbole majuscule ex AAPL, MSFT, TSLA, LVMH, AIR.'),
    
    Tool(name='cours_crypto', func=obtenir_cours_crypto,
         description='Cours d\'une crypto. '
                     'Entrée : symbole ex BTC, ETH, SOL, BNB, DOGE.'),

    # ── Outil 3 : Calculs financiers ──────────────────────────────────
    
    Tool(name='calculer_tva', func=calculer_tva,
         description='Calcule TVA et prix TTC. Entrée : prix_ht,taux ex 100,20.'),
    
    Tool(name='calculer_interets', func=calculer_interets_composes,
         description='Intérêts composés. Entrée : capital,taux_annuel,années ex 10000,5,3.'),
    
    Tool(name='calculer_marge', func=calculer_marge,
         description='Marge commerciale. Entrée : prix_vente,cout_achat ex 150,80.'),
    
    Tool(name='calculer_mensualite', func=calculer_mensualite_pret,
         description='Mensualité prêt. Entrée : capital,taux_annuel,mois ex 200000,3.5,240.'),

    # ── Outil 4 : API publique ────────────────────────────────────────
    
    Tool(name='convertir_devise', func=convertir_devise,
         description='Conversion de devises en temps réel (API Frankfurter). '
                     'Entrée : montant,DEV_SOURCE,DEV_CIBLE ex 100,USD,EUR.'),

    # ── Outil 5 : Transformation de texte ────────────────────────────
    
    Tool(name='resumer_texte', func=resumer_texte,
         description='Résume un texte et donne des statistiques. Entrée : texte complet.'),
    
    Tool(name='formater_rapport', func=formater_rapport,
         description='Formate en rapport. Entrée : Cle1:Val1|Cle2:Val2.'),
    
    Tool(name='extraire_mots_cles', func=extraire_mots_cles,
         description='Extrait les mots-clés d\'un texte. Entrée : texte complet.'),

    # ── Outil 6 : Recommandation ─────────────────────────────────────

    StructuredTool.from_function(
        func=lambda budget, categorie="Toutes", type_compte="Standard":
            recommander_produits(f"{budget},{categorie},{type_compte}"),
        name="recommander_produits",
        description='Recommandations produits selon budget, catégorie et type de compte. '
                    'Catégories : Informatique, Mobilier, Audio, Toutes. '
                    'Types : Standard, Premium, VIP.'
    ),

    # ── Outil 7 : Recherche web (A3) ─────────────────────────────────
    _tavily,

    # ── Outil 8 : PythonREPL (B2) ────────────────────────────────────
    _python_repl,

    # ── Outil 9 : Portefeuille boursier (B1) ─────────────────────────
    Tool(name='calculer_portefeuille', func=calculer_portefeuille,
         description='Calcule la valeur totale d\'un portefeuille boursier en temps réel. '
                     'Entrée : liste au format SYMBOLE:QUANTITE séparés par | '
                     'ex: AAPL:10|MSFT:5|TSLA:3'),
]


def creer_agent():
    """Crée et retourne un agent LangChain configuré avec mémoire conversationnelle."""
    from langchain_openai import ChatOpenAI
    from langchain_classic.agents import AgentExecutor, create_openai_tools_agent
    from langchain_classic.memory import ConversationBufferMemory
    from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
    import os

    # Initialisation du LLM
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
        openai_api_key=os.getenv('OPENAI_API_KEY')
    )

    # C2 – Prompt avec emplacement pour l'historique de conversation
    # MessagesPlaceholder("chat_history") → là où la mémoire injecte les échanges passés
    # MessagesPlaceholder("agent_scratchpad") → là où l'agent écrit son raisonnement
    prompt = ChatPromptTemplate.from_messages([
        ("system", "Tu es un assistant financier expert. Tu as accès à plusieurs outils pour aider l'utilisateur."),
        MessagesPlaceholder("chat_history", optional=True),
        ("human", "{input}"),
        MessagesPlaceholder("agent_scratchpad"),
    ])

    # C2 – Mémoire conversationnelle : conserve tous les échanges en mémoire
    memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

    # create_openai_tools_agent utilise le format natif OpenAI (function calling)
    # plus fiable que ReAct pour les modèles OpenAI modernes
    agent = create_openai_tools_agent(llm=llm, tools=tools, prompt=prompt)

    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        memory=memory,           # L'agent se souvient des échanges précédents
        verbose=True,
        max_iterations=10,
        handle_parsing_errors=True
    )
    return agent_executor


def interroger_agent(agent, question: str):
    """Envoie une question à l'agent et affiche la réponse finale."""
    print(f"\n{'='*60}")
    print(f"Question : {question}")
    print('='*60)
    result = agent.invoke({"input": question})
    print(f"\nRéponse finale : {result['output']}")
    return result
