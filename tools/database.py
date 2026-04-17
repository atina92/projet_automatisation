# A1 – Base de données SQLite
#
# Les dictionnaires CLIENTS et PRODUITS sont remplacés par une vraie base
# SQLite. Les fonctions gardent la même signature qu'avant — l'agent
# ne voit aucune différence.

import sqlite3
import os

# Chemin vers le fichier database.db (à la racine du projet)
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "database.db")


def _ensure_db():
    """Lance init_database() automatiquement si database.db n'existe pas encore."""
    if not os.path.exists(DB_PATH):
        from init_db import init_database
        init_database()


def get_connection():
    """Retourne une connexion SQLite."""
    _ensure_db()
    return sqlite3.connect(DB_PATH)


def rechercher_client(query: str) -> str:
    """Recherche un client par nom ou par identifiant (requête SQL)."""
    query = query.strip()
    conn = get_connection()
    cursor = conn.cursor()
    try:
        # 1) Recherche par ID exact (ex: C001)
        cursor.execute(
            "SELECT nom, solde_compte, type_compte FROM clients WHERE id = ?",
            (query.upper(),)
        )
        row = cursor.fetchone()
        if row:
            return f"Client : {row[0]} | Solde : {row[1]:.2f} € | Type de compte : {row[2]}"

        # 2) Recherche par nom (partiel, insensible à la casse)
        cursor.execute(
            "SELECT nom, solde_compte, type_compte FROM clients WHERE LOWER(nom) LIKE ?",
            (f"%{query.lower()}%",)
        )
        row = cursor.fetchone()
        if row:
            return f"Client : {row[0]} | Solde : {row[1]:.2f} € | Type de compte : {row[2]}"

        return f"Aucun client trouvé pour : '{query}'"
    finally:
        conn.close()


def rechercher_produit(query: str) -> str:
    """Recherche un produit par nom ou identifiant. Retourne prix HT, TVA, prix TTC, stock."""
    query = query.strip()
    conn = get_connection()
    cursor = conn.cursor()
    try:
        # 1) Recherche par ID exact (ex: P001)
        cursor.execute(
            "SELECT nom, prix_ht, stock FROM produits WHERE id = ?",
            (query.upper(),)
        )
        row = cursor.fetchone()

        if not row:
            # 2) Recherche par nom (partiel, insensible à la casse)
            cursor.execute(
                "SELECT nom, prix_ht, stock FROM produits WHERE LOWER(nom) LIKE ?",
                (f"%{query.lower()}%",)
            )
            row = cursor.fetchone()

        if row:
            nom, prix_ht, stock = row
            tva = prix_ht * 0.20
            prix_ttc = prix_ht + tva
            return (
                f"Produit : {nom} | Prix HT : {prix_ht:.2f} € "
                f"| TVA : {tva:.2f} € | Prix TTC : {prix_ttc:.2f} € | Stock : {stock}"
            )

        return f"Aucun produit trouvé pour : '{query}'"
    finally:
        conn.close()


def lister_tous_les_clients(query: str = "") -> str:
    """Retourne la liste complète de tous les clients."""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT id, nom, type_compte, solde_compte FROM clients")
        rows = cursor.fetchall()
        result = "Liste des clients :\n"
        for row in rows:
            result += f"  {row[0]} : {row[1]} | {row[2]} | Solde : {row[3]:.2f} €\n"
        return result
    finally:
        conn.close()
