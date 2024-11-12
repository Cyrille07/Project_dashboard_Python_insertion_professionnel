import pandas as pd
import numpy as np

# Chargement des données depuis un fichier CSV
data = pd.read_csv("data/cleaned/insertion_professionnelle_master_updated.csv", sep=';', na_values=['ns', '', 'nd'])

# Supprimer les espaces et normaliser les noms de colonnes
data.columns = data.columns.str.strip().str.lower()

# Afficher les colonnes disponibles
print("Colonnes disponibles :", data.columns)

# Remplacer les valeurs manquantes par NaN pour une meilleure gestion
data = data.fillna(np.nan)

# Convertir la colonne 'salaire_net_median_des_emplois_a_temps_plein' en valeurs numériques
# Les erreurs de conversion seront forcées en NaN
data['salaire_net_median_des_emplois_a_temps_plein'] = pd.to_numeric(
    data['salaire_net_median_des_emplois_a_temps_plein'], errors='coerce'
)

# Vérifier que la conversion a bien été effectuée
print(data['salaire_net_median_des_emplois_a_temps_plein'].head())

# Calcul du salaire médian par académie après conversion
salaire_median_academie = data.groupby('academie')['salaire_net_median_des_emplois_a_temps_plein'].median().reset_index()

# Dictionnaire associant les académies aux régions
academie_to_region = {
    "Aix-Marseille": "Provence-Alpes-Côte d'Azur",
    "Amiens": "Hauts-de-France",
    "Besançon": "Bourgogne-Franche-Comté",
    "Bordeaux": "Nouvelle-Aquitaine",
    "Caen": "Normandie",
    "Clermont-Ferrand": "Auvergne-Rhône-Alpes",
    "Corse": "Corse",
    "Créteil": "Île-de-France",
    "Dijon": "Bourgogne-Franche-Comté",
    "Grenoble": "Auvergne-Rhône-Alpes",
    "Guadeloupe": "Guadeloupe",
    "Guyane": "Guyane",
    "La Réunion": "La Réunion",
    "Lille": "Hauts-de-France",
    "Limoges": "Nouvelle-Aquitaine",
    "Lyon": "Auvergne-Rhône-Alpes",
    "Martinique": "Martinique",
    "Mayotte": "Mayotte",
    "Montpellier": "Occitanie",
    "Nancy-Metz": "Grand Est",
    "Nantes": "Pays de la Loire",
    "Nice": "Provence-Alpes-Côte d'Azur",
    "Normandie": "Normandie",
    "Orléans-Tours": "Centre-Val de Loire",
    "Paris": "Île-de-France",
    "Poitiers": "Nouvelle-Aquitaine",
    "Reims": "Grand Est",
    "Rennes": "Bretagne",
    "Rouen": "Normandie",
    "Strasbourg": "Grand Est",
    "Toulouse": "Occitanie",
    "Versailles": "Île-de-France"
}

# Ajouter une colonne "region" à partir du dictionnaire
data['region'] = data['academie'].map(academie_to_region)

# Afficher les premières lignes pour vérifier
print(data[['academie', 'region']].head())

# Calcul du salaire médian par région après conversion
salaire_median_par_region = data.groupby('region')['salaire_net_median_des_emplois_a_temps_plein'].median().reset_index()

# Fusionner les données pour ajouter la colonne "salaire_median_par_region" dans le DataFrame principal
data = pd.merge(data, salaire_median_par_region, on='region', how='left')

# Calcul de la part moyenne des femmes par région
part_femmes_par_region = data.groupby('region')['femmes'].mean().reset_index()
part_femmes_par_region.columns = ['region', 'part_femmes_par_region']

# Calcul du taux de chômage moyen par région
taux_chomage_par_region = data.groupby('region')['taux_de_chomage_regional'].mean().reset_index()
taux_chomage_par_region.columns = ['region', 'taux_chomage_moyen_par_region']

# Fusionner les données pour ajouter la colonne "part_femmes_par_region" et "taux_chomage_moyen_par_region" dans le DataFrame principal
data = pd.merge(data, part_femmes_par_region, on='region', how='left')
data = pd.merge(data, taux_chomage_par_region, on='region', how='left')

# Afficher les premières lignes pour vérifier
print(salaire_median_par_region.head())
print(part_femmes_par_region.head())
print(taux_chomage_par_region.head())

# Sauvegarder le fichier mis à jour avec le salaire médian, la part des femmes et le taux de chômage par région
data.to_csv("data/cleaned/insertion_professionnelle_master_with_region_salary_femmes_chomage.csv", sep=';', index=False)