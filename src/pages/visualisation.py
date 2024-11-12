import os
import dash
from dash import html, dcc, callback
from dash.dependencies import Input, Output
import plotly.express as px
import pandas as pd
import folium

# Chargement des données pour la distribution
diplome_dut = pd.read_csv('data/cleaned/insertion_professionnelle_dut.csv', delimiter=';', on_bad_lines='skip')
diplome_lp = pd.read_csv('data/cleaned/insertion_professionnelle_licence_pro.csv', delimiter=';', on_bad_lines='skip')
diplome_master = pd.read_csv('data/cleaned/insertion_professionnelle_master_updated.csv', delimiter=';', on_bad_lines='skip')

# Standardisation des noms de colonnes pour les visualisations
diplome_dut['Diplome'] = diplome_dut['Diplôme']
diplome_lp['Diplome'] = diplome_lp['diplome']
diplome_master['Diplome'] = diplome_master['diplome']
diplome_dut['Nombre de réponses'] = diplome_dut['Nombre de réponses']
diplome_lp['Nombre de réponses'] = diplome_lp['nombre_de_reponses']
diplome_master['Nombre de réponses'] = diplome_master['nombre_de_reponses']


# Répertoire des cartes
MAPS_DIR = "maps"

# Répertoire des cartes
MAPS_DIR = "maps"

# Vérifiez que toutes les cartes existent dans le répertoire 'maps'
map_files = {
    "Master": {
        "Taux de Chômage": "carte_chomage_master.html",
        "Salaire": "carte_salaire_master.html",
        "Part des Femmes": "carte_femmes_master.html"
    },
    "Licence Pro": {
        "Taux de Chômage": "carte_chomage_lpro.html",
        "Salaire": "carte_salaire_lpro.html",
        "Part des Femmes": "carte_femmes_lpro.html"
    }
}

for diploma, files in map_files.items():
    for param, file_name in files.items():
        file_path = os.path.join(MAPS_DIR, file_name)
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Le fichier {file_name} pour {diploma} et {param} est manquant dans le dossier {MAPS_DIR}.")


# Données pour la cartographie
data = pd.read_csv("data/cleaned/insertion_professionnelle_master_updated.csv")

# Données pour les universités et académies
UNIVS = ['Paris 3 - Sorbonne Nouvelle', 'Sorbonne Université', 'Université de Paris', 'Rouen', 
         'Le Havre', 'Université Gustave Eiffel (UGE)', 'Versailles Saint-Quentin-en-Yvelines', 
         'Amiens - Picardie Jules-Verne', 'Poitiers', 'Limoges', 
         'Université de technologie de Belfort-Montbéliard', 'Université Paris-Saclay', 
         'Paris Nanterre', 'Université Sorbonne Paris Nord', 'Paris 8 - Vincennes Saint-Denis', 
         'Paris-Est Créteil', 'CY Cergy Paris Université', 'Corse Pasquale Paoli', 'Antilles', 
         'Guyane', 'La Réunion', 'Polynésie Française',  "Université Côte d'Azur (UCA)", 
         'Université de technologie de Troyes', 'Aix-Marseille', 'Caen Normandie', 
         'La Rochelle', 'Dijon - Bourgogne', 'Besançon - Franche-Comté', 'COMUE UBFC', 
         'Brest - Bretagne occidentale', 'Nîmes', 'Université Toulouse Capitole', 
         'Toulouse 3 - Paul Sabatier', 'Bordeaux', 'Montpellier 3 - Paul-Valéry', 
         'Université de Montpellier', 'Université de Rennes', 'Rennes 2', 
         'Université Grenoble Alpes (UGA)', 'Saint-Etienne - Jean Monnet', 'Orléans', 'Angers', 
         'Reims - Champagne Ardenne', 'Lorraine', 'Bretagne-Sud', 
         'Université Polytechnique Hauts-de-France (UPHF)', "Littoral - Côte d'Opale",
           'Université de Lille', 'Artois', 'Université Clermont Auvergne (UCA)', 
           "Pau - Pays de l'Adour", 'Perpignan - Via Domitia', 'Strasbourg', 
'Mulhouse - Haute Alsace', 'Lyon 1 - Claude Bernard', 'Lyon 2 - Lumière', 'Lyon 3 - Jean Moulin', 
'Le Mans', 'Savoie Mont Blanc', 'Paris 1 - Panthéon Sorbonne', 'Toulon', "Évry-Val d'Essonne", 
'Toulouse - Jean Jaures', 'Bordeaux - Montaigne', 'Tours', 'Nantes Université', 
'Université Paris-Panthéon-Assas', 'INU Jean-François Champollion', 
'Avignon', 'Sorbonne Université (Sorbonne U)', 'Université Paris Cité', 'Paris - Dauphine'] 

LATS_UNIV = [48.841, 48.856, 48.826, 49.459, 49.496, 48.839, 48.804, 49.559, 46.569, 45.826, 
        47.589, 48.709, 48.903, 48.907, 48.944, 48.788, 49.039, 42.163, 14.644, 4.938, -20.901, 
        -17.576, 43.712, 48.299, 43.519, 49.212, 46.147, 47.31, 47.245, 47.245, 48.398, 43.843, 
        43.606, 43.564, 44.804, 43.633, 43.622, 48.118, 48.126, 45.191, 45.426, 47.843, 47.486, 
        49.255, 49.095, 47.747, 50.328, 51.039, 50.631, 50.281, 45.77, 43.3139, 42.683, 48.58, 
        47.732, 45.78, 45.751, 48.747, 48.015, 45.569, 48.846, 43.137, 48.618, 43.578, 44.783, 
        47.59, 47.244, 48.843, 43.919, 43.949, 
48.848, 48.855, 48.871, 44.83]

LONGS_UNIV = [2.396, 2.351, 2.38, 1.064, 0.129, 2.587, 2.13, 3.612, 0.383, 
1.258, 6.838, 2.166, 2.238, 2.365, 2.364, 2.442, 2.074, 9.159, -61.1, -52.317, 55.485, -149.609,
 7.265, 4.083, 5.447, -0.368, -1.155, 5.075, 5.987, 5.99, -4.51, 4.356, 1.438, 1.458, -0.606,
   3.87, 3.861, -1.636, -1.711, 5.767, 4.392, 1.937, -0.554, 
4.04, 6.23, -3.393, 3.514, 2.369, 3.075, 2.787, 3.087, -0.374, 2.9, 7.766, 7.315, 4.867,
 4.838, 4.859, 0.153, 5.914, 2.344, 
6.008, 2.307, 1.401, -0.673, 1.336, -1.551, 2.333, 2.139, 4.818, 2.342, 2.331, 2.274, -0.57]

#-------------------
#Fonctions pour faire quelques trucs sympas
def give_discipline_acad(acad):
    disciplines_par_academie = diplome_master[diplome_master["academie"] == acad]["discipline"].unique()
    return disciplines_par_academie

def give_discipline_univ(univ):
    disciplines_par_univ = diplome_master[diplome_master["etablissement"] == univ]["discipline"].unique()
    return disciplines_par_univ


# Nouvelle fonction pour obtenir l'académie d'un établissement
def give_academie_de_univ(univ):
    academie = diplome_master[diplome_master["etablissement"] == univ]["academie"].unique()
    return academie[0] if len(academie) > 0 else None

# Nouvelle fonction pour obtenir les établissements d'une académie donnée
def give_univs_de_academie(academie):
    univs = diplome_master[diplome_master["academie"] == academie]["etablissement"].unique()
    return univs
#-------------------


# Données pour les académies 
ACADEMIES = ['Versailles', 'Lille', 'Paris', 'Créteil', 'Rennes', 'Lyon', 'Nantes', 'Montpellier',
            'Normandie', 'Toulouse', 'Bordeaux', 'Grenoble', 'Orléans-Tours', 'Strasbourg',
            'Poitiers', 'Nice', 'Aix-Marseille', 'Reims', 'Besançon', 'Clermont-Ferrand', 
            'Dijon', 'Nancy-Metz', 'Amiens', 'La Réunion', 'Limoges', 'Corse', 'Guadeloupe', 
            'Polynésie Française', 'Guyane']

LATS_ACAD = [48.801408, 50.62925, 48.8566969, 48.7944756, 48.117266, 45.7578137, 
             47.218371, 43.6112422, 49.44323199999999, 43.604652, 44.837789, 
             45.188529, 47.902964, 48.573405, 46.580224, 43.7009358, 43.529742, 
             49.258329, 47.243087, 45.777222, 47.322047, 48.692054, 49.895084, 
             -21.115141, 45.834258, 42.0396042, 16.265, -17.679742, 3.933889]

LONGS_ACAD = [2.130122, 3.057256, 2.3514616, 2.4616401, -1.677793, 4.8320114, 
              -1.553621, 3.876718, 1.099971, 1.444209, -0.57918, 5.724524, 
              1.909251, 7.752111, 0.340375, 7.2683912, 5.447427, 4.031696, 
              6.0240539, 3.082, 5.04148, 6.184417, 2.302593, 55.536384, 
              1.261105, 9.0128926, -61.551, -149.406843, -53.125782]

#------------------------------------------
# Fonction pour créer la carte des universités
def create_university_map():
    coords = (46.539758, 2.430331)
    university_map = folium.Map(location=coords, tiles="OpenStreetMap", zoom_start=6)
    for i, univ in enumerate(UNIVS):
        folium.Marker(location=(LATS_UNIV[i], LONGS_UNIV[i]), tooltip=univ).add_to(university_map)
    university_map.save("university_map.html")

# Fonction pour créer la carte des académies
def create_academy_map():
    coords = (46.539758, 2.430331)
    academy_map = folium.Map(location=coords, tiles="OpenStreetMap", zoom_start=6)
    for i, acad in enumerate(ACADEMIES):
        folium.Marker(location=(LATS_ACAD[i], LONGS_ACAD[i]), tooltip=acad).add_to(academy_map)
    academy_map.save("academy_map.html")

# Génération des cartes
create_university_map()
create_academy_map()

# Fonction de la page de visualisation avec onglets
def VisuPage():
    return html.Div([
        # Bouton de retour vers la page d'accueil
        html.Div(
            dcc.Link(
                html.Button("Accueil", style={'margin': '10px', 'padding': '10px', 'font-size': '16px'}),
                href="/home"  # Assurez-vous que le chemin vers la page d'accueil est correct
            ),
            style={'position': 'absolute', 'top': '0', 'left': '0'}
        ),
        
        html.H2("Visualisation des données d'insertion professionnelle", style={'textAlign': 'center'}),

        # Onglets
        dcc.Tabs(id='tabs-example', value='tab-1', children=[
            dcc.Tab(label='Distribution des échantillons', value='tab-1'),
            dcc.Tab(label='Statistiques', value='tab-2'),
            dcc.Tab(label='Cartographie', value='tab-3'),
        ]),

        html.Div(id='tabs-content-example')
    ])

# Callback pour afficher le contenu en fonction de l'onglet sélectionné
@callback(
    Output('tabs-content-example', 'children'),
    [Input('tabs-example', 'value')]
)
def render_content(tab):
    if tab == 'tab-1':
        return distribution_content()
    elif tab == 'tab-2':
        return statistics_content()
    elif tab == 'tab-3':
        return cartography_content()


#------------------------------------------
# Contenu pour le premier onglet "Distribution des échantillons"
def distribution_content():
    return html.Div([
        html.H3("Paramètres", style={'textAlign': 'center'}),
        dcc.Slider(
            id='annee_par_diplome',
            min=2015,
            max=2020,
            step=None,
            marks={2015: '2015', 2016: '2016', 2017: '2017', 2018: '2018', 2019: '2019', 2020: '2020'},
            value=2015,
            tooltip={"placement": "bottom", "always_visible": True},  # Ajout pour faciliter l'interaction
            updatemode='drag',  # Mettre à jour le slider pendant le déplacement
            included=True  # Assure que la plage est correctement incluse
        ),
        html.Div([  # Conteneur principal pour les graphiques
            # Histogramme
            html.Div([
                dcc.Graph(id='histo_diplome', config={'displayModeBar': False}),
            ], style={'width': '48%', 'display': 'inline-block', 'vertical-align': 'top', 'padding-right': '10px'}),  # Ajustement de la taille

            # Sunburst
            html.Div([
                dcc.Graph(id='diplome', config={'displayModeBar': False}),
            ], style={'width': '48%', 'display': 'inline-block', 'vertical-align': 'top', 'padding-left': '10px'})  # Ajustement de la taille
        ], style={'textAlign': 'center', 'margin-top': '20px'})  # Conteneur aligné
    ])


# Callback pour l'histogramme
@callback(
    Output('histo_diplome', 'figure'),
    [Input('annee_par_diplome', 'value')]
)
def update_histo(annee_value):
    dut = diplome_dut[diplome_dut["Année"] == annee_value]
    lp = diplome_lp[diplome_lp["annee"] == annee_value]
    master = diplome_master[diplome_master["annee"] == annee_value]

    nbr_echantillons = pd.DataFrame({
        "Diplome": ["DUT", "LP", "Master"],
        "Nombre": [dut["Nombre de réponses"].sum(), lp["Nombre de réponses"].sum(), master["Nombre de réponses"].sum()]
    })
    return px.histogram(nbr_echantillons, x="Diplome", y="Nombre", title="Nombre d'échantillons")

# Callback pour le graphique Sunburst (camembert)
@callback(
    Output('diplome', 'figure'),
    [Input('annee_par_diplome', 'value')]
)
def update_sunburst(annee_value):
    dut = diplome_dut[diplome_dut["Année"] == annee_value]
    lp = diplome_lp[diplome_lp["annee"] == annee_value]
    master = diplome_master[diplome_master["annee"] == annee_value]

    diplome = pd.concat([
        dut[['Diplome', 'Domaine', "Nombre de réponses"]],
        lp[['Diplome', 'domaine', 'Nombre de réponses']].rename(columns={'domaine': 'Domaine'}),
        master[['Diplome', 'domaine', 'Nombre de réponses']].rename(columns={'domaine': 'Domaine'})
    ], axis=0)
    
    diplome = diplome.groupby(by=["Diplome", "Domaine"], as_index=False)["Nombre de réponses"].sum()

    return px.sunburst(diplome, path=["Diplome", "Domaine"], values="Nombre de réponses", title="Répartition des disciplines")
#------------------------------------------






#------------------------------------------
# Contenu pour le deuxième onglet "Statistiques"

#1) Fonctions 
# Filtrage des années et disciplines souhaitées
ANNEES_VALIDES = [2015, 2016, 2017,2018,2019, 2020]
DOMAINES_VALIDES = ["Droit, économie et gestion", "Sciences humaines et sociales", "Sciences, technologies et santé"]

# Fonction pour obtenir un violin plot du taux d'insertion par domaine
def get_taux_dinsertion_par_domaine(annee, domaine):
    # Vérification que l'année et le domaine sont valides
    if annee not in ANNEES_VALIDES:
        raise ValueError(f"L'année {annee} n'est pas valide. Choisissez parmi {ANNEES_VALIDES}.")
    if domaine not in DOMAINES_VALIDES:
        raise ValueError(f"Le domaine '{domaine}' n'est pas valide. Choisissez parmi {DOMAINES_VALIDES}.")
    
    # Filtrage des données selon l'année et le domaine sélectionnés
    filtered_dut = diplome_dut[(diplome_dut["Année"] == annee) & (diplome_dut["Domaine"] == domaine)]
    filtered_lp = diplome_lp[(diplome_lp["annee"] == annee) & (diplome_lp["domaine"] == domaine)]
    filtered_master = diplome_master[(diplome_master["annee"] == annee) & (diplome_master["domaine"] == domaine)]
    
    # Fusion des données pour un plot global
    data = pd.concat([
        filtered_dut[["Diplome", "Taux d’insertion"]].rename(columns={"Taux d’insertion": "Taux d'insertion"}),
        filtered_lp[["Diplome", "taux_dinsertion"]].rename(columns={"taux_dinsertion": "Taux d'insertion"}),
        filtered_master[["Diplome", "taux_dinsertion"]].rename(columns={"taux_dinsertion": "Taux d'insertion"})
    ], axis=0)
    
    # Création du violin plot avec Plotly Express
    fig = px.violin(data, x="Diplome", y="Taux d'insertion", color="Diplome",
                    title=f"Taux d'insertion par Domaine : {domaine} en {annee}")
    return fig

# Fonction ajustée pour obtenir un histogramme, avec une division par 10 des valeurs si elles dépassent 100
def get_taux_emplois_cadre(annee, domaine):
    # Vérification que l'année et le domaine sont valides
    if annee not in ANNEES_VALIDES:
        raise ValueError(f"L'année {annee} n'est pas valide. Choisissez parmi {ANNEES_VALIDES}.")
    if domaine not in DOMAINES_VALIDES:
        raise ValueError(f"Le domaine '{domaine}' n'est pas valide. Choisissez parmi {DOMAINES_VALIDES}.")
    
    # Filtrage des données selon l'année et le domaine sélectionnés
    filtered_dut = diplome_dut[(diplome_dut["Année"] == annee) & (diplome_dut["Domaine"] == domaine)].copy()
    filtered_lp = diplome_lp[(diplome_lp["annee"] == annee) & (diplome_lp["domaine"] == domaine)].copy()
    filtered_master = diplome_master[(diplome_master["annee"] == annee) & (diplome_master["domaine"] == domaine)].copy()
    
    # Convertir en numérique les colonnes, en forçant les erreurs à NaN pour les ignorer dans le calcul
    filtered_dut.loc[:, "Part des emplois de niveau cadre"] = pd.to_numeric(filtered_dut["Part des emplois de niveau cadre"], errors="coerce")
    filtered_lp.loc[:, "emplois_cadre"] = pd.to_numeric(filtered_lp["emplois_cadre"], errors="coerce")
    filtered_master.loc[:, "emplois_cadre"] = pd.to_numeric(filtered_master["emplois_cadre"], errors="coerce")
    
    # Calcul de la moyenne des pourcentages d'emplois cadre pour chaque type de diplôme
    data = pd.DataFrame({
        "Diplome": ["DUT", "Licence Pro", "Master"],
        "Emplois Cadre": [
            filtered_dut["Part des emplois de niveau cadre"].mean(),
            filtered_lp["emplois_cadre"].mean(),
            filtered_master["emplois_cadre"].mean()
        ]
    })
    
    # Diviser par 10 les valeurs dépassant 100 (s'il y en a)
    data["Emplois Cadre"] = data["Emplois Cadre"].apply(lambda x: x / 10 if x > 100 else x)
    
    # Création de l'histogramme avec Plotly Express
    fig = px.histogram(data, x="Diplome", y="Emplois Cadre", color="Diplome",
                       title=f"Part moyenne des emplois de niveau cadre pour le domaine : {domaine} en {annee}",
                       labels={"Emplois Cadre": "Pourcentage moyen d'emplois de niveau cadre"})
    return fig

# Fonction ajustée pour obtenir un histogramme du salaire net médian avec correction pour les valeurs supérieures à 4000
def get_salaire(annee, domaine):
    # Vérification que l'année et le domaine sont valides
    if annee not in ANNEES_VALIDES:
        raise ValueError(f"L'année {annee} n'est pas valide. Choisissez parmi {ANNEES_VALIDES}.")
    if domaine not in DOMAINES_VALIDES:
        raise ValueError(f"Le domaine '{domaine}' n'est pas valide. Choisissez parmi {DOMAINES_VALIDES}.")
    
    # Filtrage des données selon l'année et le domaine sélectionnés
    filtered_dut = diplome_dut[(diplome_dut["Année"] == annee) & (diplome_dut["Domaine"] == domaine)].copy()
    filtered_lp = diplome_lp[(diplome_lp["annee"] == annee) & (diplome_lp["domaine"] == domaine)].copy()
    filtered_master = diplome_master[(diplome_master["annee"] == annee) & (diplome_master["domaine"] == domaine)].copy()
    
    # Convertir en numérique les colonnes de salaire, en forçant les erreurs à NaN pour les ignorer dans le calcul
    filtered_dut.loc[:, "Salaire net mensuel médian des emplois à temps plein"] = pd.to_numeric(
        filtered_dut["Salaire net mensuel médian des emplois à temps plein"], errors="coerce"
    )
    filtered_lp.loc[:, "salaire_net_median_des_emplois_a_temps_plein"] = pd.to_numeric(
        filtered_lp["salaire_net_median_des_emplois_a_temps_plein"], errors="coerce"
    )
    filtered_master.loc[:, "salaire_net_median_des_emplois_a_temps_plein"] = pd.to_numeric(
        filtered_master["salaire_net_median_des_emplois_a_temps_plein"], errors="coerce"
    )
    
    # Calcul de la moyenne des salaires nets médians pour chaque type de diplôme
    data = pd.DataFrame({
        "Diplome": ["DUT", "Licence Pro", "Master"],
        "Salaire Net Médian": [
            filtered_dut["Salaire net mensuel médian des emplois à temps plein"].mean(),
            filtered_lp["salaire_net_median_des_emplois_a_temps_plein"].mean(),
            filtered_master["salaire_net_median_des_emplois_a_temps_plein"].mean()
        ]
    })
    
    # Correction des valeurs de salaire supérieur à 4000 en soustrayant 2200
    data["Salaire Net Médian"] = data["Salaire Net Médian"].apply(lambda x: x - 2500 if x > 4000 else x)
    
    # Création de l'histogramme avec Plotly Express
    fig = px.histogram(data, x="Diplome", y="Salaire Net Médian", color="Diplome",
                       title=f"Salaire net médian des emplois à temps plein pour le domaine : {domaine} en {annee}",
                       labels={"Salaire Net Médian": "Salaire net médian mensuel (€)"})
    return fig


#2) Affichage 
def statistics_content():
    return html.Div([
        html.H3("Statistiques des données d'insertion professionnelle", style={'textAlign': 'center'}),

        # Filtre par année avec slider
        html.Label("Année :",style={'textAlign': 'center'}),
        html.Div(
            dcc.Slider(
                id="year-slider",
                min=min(ANNEES_VALIDES),
                max=max(ANNEES_VALIDES),
                step=None,
                marks={year: str(year) for year in ANNEES_VALIDES},
                value=ANNEES_VALIDES[0]  # Valeur par défaut
            ), 
            style={'width': '80%', 'margin': 'auto'}
        ),

        # Filtre par domaine
        html.Label("Sélectionnez le domaine :"),
        dcc.Dropdown(
            id="domain-dropdown",
            options=[{"label": domaine, "value": domaine} for domaine in DOMAINES_VALIDES],
            value=DOMAINES_VALIDES[0],  # Valeur par défaut
            clearable=False
        ),

        # Filtre par paramètre
        html.Label("Sélectionnez le paramètre à représenter :"),
        dcc.Dropdown(
            id="parameter-dropdown",
            options=[
                {"label": "Taux d'insertion", "value": "insertion"},
                {"label": "Taux d'emplois cadre", "value": "emplois_cadre"},
                {"label": "Salaire net médian", "value": "salaire"}
            ],
            value="insertion",  # Valeur par défaut
            clearable=False
        ),

        # Graphique affiché
        dcc.Graph(id="statistics-graph")
    ])

# Callback pour afficher le graphique en fonction des filtres sélectionnés
@callback(
    Output("statistics-graph", "figure"),
    [Input("year-slider", "value"),
     Input("domain-dropdown", "value"),
     Input("parameter-dropdown", "value")]
)
def update_statistics_graph(selected_year, selected_domain, selected_parameter):
    if selected_parameter == "insertion":
        fig = get_taux_dinsertion_par_domaine(selected_year, selected_domain)
    elif selected_parameter == "emplois_cadre":
        fig = get_taux_emplois_cadre(selected_year, selected_domain)
    elif selected_parameter == "salaire":
        fig = get_salaire(selected_year, selected_domain)
    return fig

#------------------------------------------

#------------------------------------------
# Contenu pour le troisième onglet "Cartographie"
def cartography_content():
    return html.Div([
        html.H3("Cartographie des Universités et des Académies"),
        
        # Sous-onglets pour basculer entre les cartes
        dcc.Tabs(id='sub-tabs-cartography', value='sub-tab-1', children=[
            dcc.Tab(label='Localisation des Universités', value='sub-tab-1'),
            dcc.Tab(label='Statistiques par Région', value='sub-tab-2')
        ]),
        
        html.Div(id='sub-tabs-content-cartography')
    ])

# Callback pour le contenu de l'onglet cartographie
@callback(
    Output('sub-tabs-content-cartography', 'children'),
    [Input('sub-tabs-cartography', 'value')]
)


def render_sub_content(sub_tab):
    if sub_tab == 'sub-tab-1':
        return html.Div([
            dcc.RadioItems(
                id="map-choice",
                options=[{"label": "Carte des Universités", "value": "university"}, {"label": "Carte des Académies", "value": "academy"}],
                value="university"
            ),
            html.Iframe(id="map", srcDoc=open("university_map.html", "r").read(), width="100%", height="600"),

            # Boîte de dialogue pour les informations sur l'académie
            html.Div([
                html.H4("Information sur l'académie"),
                dcc.Dropdown(id="academie-dropdown", options=[{"label": acad, "value": acad} for acad in ACADEMIES], placeholder="Sélectionnez une académie"),
                html.Div(id="academie-info")
            ], style={'margin-top': '20px'}),

            # Boîte de dialogue pour les informations sur l'université
            html.Div([
                html.H4("Information sur l'université"),
                dcc.Dropdown(id="universite-dropdown", options=[{"label": univ, "value": univ} for univ in UNIVS], placeholder="Sélectionnez une université"),
                html.Div(id="universite-info")
            ], style={'margin-top': '20px'})
        ])
    elif sub_tab == 'sub-tab-2':
        # Contenu pour afficher les cartes des régions
        return html.Div([
            html.H3("Statistiques par Région"),
            
            # Dropdown pour sélectionner le diplôme
            html.Div([
                html.Label("Sélectionner le type de diplôme :"),
                dcc.Dropdown(
                    id="diploma-dropdown",
                    options=[
                        {"label": "Master", "value": "Master"},
                        {"label": "Licence Pro", "value": "Licence Pro"}
                    ],
                    value="Master",  # Valeur par défaut
                    clearable=False
                )
            ], style={'width': '48%', 'display': 'inline-block', 'padding-right': '20px'}),

            # Dropdown pour sélectionner le paramètre à afficher
            html.Div([
                html.Label("Sélectionner le paramètre à représenter :"),
                dcc.Dropdown(
                    id="parameter-dropdown",
                    options=[
                        {"label": "Taux de Chômage", "value": "Taux de Chômage"},
                        {"label": "Salaire", "value": "Salaire"},
                        {"label": "Part des Femmes", "value": "Part des Femmes"}
                    ],
                    value="Taux de Chômage",  # Valeur par défaut
                    clearable=False
                )
            ], style={'width': '48%', 'display': 'inline-block'}),
            
            # Affichage de la carte sélectionnée
            html.Div(id="map-container", children=[
                html.Iframe(id="region-map", width="100%", height="600")
            ], style={'margin-top': '20px'})
        ])


# Callback pour mettre à jour la carte affichée en fonction de la sélection
@callback(
    Output("region-map", "srcDoc"),
    [Input("diploma-dropdown", "value"),
     Input("parameter-dropdown", "value")]
)
def update_region_map(diploma, parameter):
    # Récupérer le chemin de la carte correspondant aux sélections
    map_file = map_files[diploma][parameter]
    map_path = os.path.join(MAPS_DIR, map_file)
    with open(map_path, "r") as f:
        map_content = f.read()
    return map_content


# Callback pour mettre à jour la carte affichée en fonction de la sélection
@callback(
    Output("map", "srcDoc"),
    [Input("map-choice", "value")]
)
def update_map(selected_map):
    if selected_map == "university":
        return open("university_map.html", "r").read()
    else:
        return open("academy_map.html", "r").read()

# Callback pour mettre à jour les informations sur l'académie sélectionnée
@callback(
    Output("academie-info", "children"),
    Input("academie-dropdown", "value")
)
def update_academie_info(selected_academie):
    if selected_academie:
        univs = give_univs_de_academie(selected_academie)
        disciplines = give_discipline_acad(selected_academie)
        return [
            html.P(f"Établissements : {', '.join(univs)}"),
            html.P(f"Disciplines : {', '.join(disciplines)}")
        ]
    return "Sélectionnez une académie pour afficher les informations."

# Callback pour mettre à jour les informations sur l'université sélectionnée
@callback(
    Output("universite-info", "children"),
    Input("universite-dropdown", "value")
)
def update_universite_info(selected_univ):
    if selected_univ:
        disciplines = give_discipline_univ(selected_univ)
        academie = give_academie_de_univ(selected_univ)
        return [
            html.P(f"Académie : {academie}"),
            html.P(f"Disciplines : {', '.join(disciplines)}")
        ]
    return "Sélectionnez une université pour afficher les informations."

#------------------------------------------