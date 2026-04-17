# A2 – Cours boursiers réels via yfinance
#
# Remplace les variations aléatoires par de vraies données de marché.
# Interface de sortie identique à avant (même format de chaîne retournée).

import yfinance as yf


def obtenir_cours_action(symbole: str) -> str:
    """Retourne le cours réel d'une action via yfinance (cours, variation du jour, volume)."""
    symbole = symbole.strip().upper()
    try:
        ticker = yf.Ticker(symbole)
        info = ticker.fast_info

        cours = info.last_price
        if cours is None:
            return f"Action '{symbole}' non trouvée ou données indisponibles."

        # Variation du jour = ((cours actuel - cours d'ouverture) / cours d'ouverture) × 100
        open_price = info.open
        if open_price and open_price > 0:
            variation_pct = ((cours - open_price) / open_price) * 100
        else:
            variation_pct = 0.0

        volume = info.three_month_average_volume or 0
        tendance = '📈' if variation_pct >= 0 else '📉'

        return (
            f"{symbole} {tendance} : {cours:.2f} $ ({variation_pct:+.2f}%)"
            f" | Volume : {volume:,.0f}"
        )

    except Exception as e:
        return f"Erreur lors de la récupération de '{symbole}' : {str(e)}"


def obtenir_cours_crypto(symbole: str) -> str:
    """Retourne le cours réel d'une cryptomonnaie via yfinance (cours, variation du jour, volume)."""
    symbole = symbole.strip().upper()

    # yfinance utilise le format SYMBOL-USD pour les cryptomonnaies
    ticker_symbole = f"{symbole}-USD"
    try:
        ticker = yf.Ticker(ticker_symbole)
        info = ticker.fast_info

        cours = info.last_price
        if cours is None:
            return f"Crypto '{symbole}' non trouvée ou données indisponibles."

        open_price = info.open
        if open_price and open_price > 0:
            variation_pct = ((cours - open_price) / open_price) * 100
        else:
            variation_pct = 0.0

        volume = info.three_month_average_volume or 0
        tendance = '📈' if variation_pct >= 0 else '📉'

        return (
            f"{symbole} {tendance} : {cours:.2f} $ ({variation_pct:+.2f}%)"
            f" | Volume : {volume:,.0f}"
        )

    except Exception as e:
        return f"Erreur lors de la récupération de '{symbole}' : {str(e)}"
