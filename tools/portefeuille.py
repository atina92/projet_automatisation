# B1 – Calcul de portefeuille boursier
#
# Cet outil calcule la valeur totale d'un portefeuille d'actions
# en récupérant les cours réels via yfinance.

import yfinance as yf


def calculer_portefeuille(input_str: str) -> str:
    """
    Calcule la valeur totale d'un portefeuille boursier.

    Entrée : liste d'actions au format SYMBOLE:QUANTITE séparés par |
             ex: "AAPL:10|MSFT:5|TSLA:3"

    Retourne : la valeur de chaque ligne, la valeur totale
               et la variation globale du jour.
    """

    # TODO 1 : Parser input_str pour obtenir une liste de tuples (symbole, quantite)
    #          Indice : utilise .split("|") puis .split(":") sur chaque élément
    #          Résultat attendu ex: [("AAPL", 10), ("MSFT", 5), ("TSLA", 3)]
    input = input_str.strip().upper()
    L = input.split("|")
        
    # TODO 2 : Pour chaque (symbole, quantite) :
    #          - Récupérer le cours actuel via yf.Ticker(symbole).fast_info.last_price
    #          - Récupérer le cours d'ouverture via .fast_info.open
    #          - Calculer la valeur de la ligne : cours * quantite
    #          - Calculer la variation du jour en % : ((cours - open) / open) * 100
    #          - Stocker les résultats dans une liste
    resultats = [] 
    for i in L:
        symbole, quantite = i.split(":")
        quantite = int(quantite)
        info = yf.Ticker(symbole).fast_info
        cours = info.last_price
        open_price = info.open
        valeur = cours * quantite
        variation = ((cours - open_price) / open_price) * 100

        resultats.append((symbole, quantite, cours, variation, valeur))
        

    # TODO 3 : Calculer la valeur totale du portefeuille (somme de toutes les lignes)
    total = 0
    resultat = ""
    for (s, q, c, variation, v) in resultats:
        total += v
        resultat += f"{s} x{q} : {c:.2f} $ ({variation:+.2f}%) = {v:.2f} $\n"

    resultat += "─" * 40 + "\n"
    resultat += f"Valeur totale : {total:.2f} $"
    return resultat
