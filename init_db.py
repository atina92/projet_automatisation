"""
A1 – Initialisation de la base de données SQLite.

Usage : python init_db.py

Crée database.db avec les tables 'clients' et 'produits'
et insère les données initiales.
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "database.db")


def init_database():
    """Crée les tables et insère les données initiales."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # ── Création des tables ────────────────────────────────────────────────────
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clients (
            id               TEXT PRIMARY KEY,
            nom              TEXT NOT NULL,
            email            TEXT,
            ville            TEXT,
            solde_compte     REAL,
            type_compte      TEXT,
            date_inscription TEXT,
            achats_total     REAL
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS produits (
            id      TEXT PRIMARY KEY,
            nom     TEXT NOT NULL,
            prix_ht REAL,
            stock   INTEGER
        )
    ''')

    # ── Insertion des clients ──────────────────────────────────────────────────
    clients = [
        ("C001", "Marie Dupont",   "marie.dupont@email.fr", "Paris", 15420.50, "Premium",  "2021-03-15", 8750.00),
        ("C002", "Jean Martin",    None, None,  3200.00, "Standard", None, None),
        ("C003", "Sophie Bernard", None, None, 28900.00, "VIP",      None, None),
        ("C004", "Lucas Petit",    None, None,   750.00, "Standard", None, None),
    ]
    cursor.executemany('''
        INSERT OR REPLACE INTO clients
            (id, nom, email, ville, solde_compte, type_compte, date_inscription, achats_total)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', clients)

    # ── Insertion des produits ─────────────────────────────────────────────────
    produits = [
        ("P001", "Ordinateur portable Pro", 899.00,  45),
        ("P002", "Souris ergonomique",       49.90, 120),
        ("P003", "Bureau réglable",          350.00,  18),
        ("P004", "Casque audio sans fil",    129.00,  67),
        ("P005", "Écran 27 pouces 4K",       549.00,  30),
    ]
    cursor.executemany('''
        INSERT OR REPLACE INTO produits (id, nom, prix_ht, stock)
        VALUES (?, ?, ?, ?)
    ''', produits)

    conn.commit()
    conn.close()
    print(f"Base de données créée : {DB_PATH}")
    print("Tables 'clients' et 'produits' initialisées.")


if __name__ == "__main__":
    init_database()
