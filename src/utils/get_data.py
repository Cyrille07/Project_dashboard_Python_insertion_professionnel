import pandas as pd

def load_master_data():
    # Exemple de chargement de données pour les universités
    return pd.read_csv("data/cleaned/insertion_professionnelle_master_updated.csv")

def load_liste_etablissements():
    # Exemple de chargement de données pour les académies
    return pd.read_csv("data/cleaned/etablissements_lat_long_updated.csv")
