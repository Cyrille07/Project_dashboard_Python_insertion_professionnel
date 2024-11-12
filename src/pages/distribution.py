import dash
from dash import html, dcc, callback
from dash.dependencies import Input, Output
import plotly.express as px
import pandas as pd

# Exemple de chargement des données
# Remplace cela par tes vraies données
diplome_dut = pd.read_csv('data/cleaned/insertion_professionnelle_dut.csv', delimiter=';', on_bad_lines='skip')
diplome_lp = pd.read_csv('data/cleaned/insertion_professionnelle_licence_pro.csv', delimiter=';', on_bad_lines='skip')
diplome_master = pd.read_csv('data/cleaned/insertion_professionnelle_master_updated.csv', delimiter=';', on_bad_lines='skip')

def Dist():
    return html.Div([
        # Paramètres avec le Slider pour choisir l'année
        html.H3("Paramètres", style={'textAlign': 'center'}),
        html.Div(
            dcc.Slider(
                id='annee_par_diplome',
                min=2013,
                max=2016,
                step=None,
                marks={
                    2013: '2013',
                    2014: '2014',
                    2015: '2015',
                    2016: '2016'
                },
                value=2013
            ),
            style={'width': '80%', 'margin': 'auto'}
        ),
        
        # Les deux graphiques (Histogramme et Camembert)
        html.Div([
            # Histogramme
            html.Div([
                dcc.Graph(id='histo_diplome')
            ], style={'width': '48%', 'display': 'inline-block'}),

            # Camembert (Sunburst)
            html.Div([
                dcc.Graph(id='diplome')
            ], style={'width': '48%', 'display': 'inline-block'})
        ], style={'textAlign': 'center', 'padding': '20px'})
    ])

# Callback pour l'histogramme
@callback(
    dash.dependencies.Output('histo_diplome', 'figure'),
    [dash.dependencies.Input('annee_par_diplome', 'value')]
)
def get_histo_par_diplome(annee_value):
    # Filtrage des données selon l'année choisie
    dut = diplome_dut[diplome_dut["Année"] == annee_value]
    lp = diplome_lp[diplome_lp["annee"] == annee_value]
    master = diplome_master[diplome_master["annee"] == annee_value]

    # Créer un DataFrame pour l'histogramme
    nbr_echantillons = pd.DataFrame({
        "Diplome": ["DUT", "LP", "Master"],
        "Nombre": [
            dut["Nombre de réponses"].sum(),
            lp["Nombre de réponses"].sum(),
            master["nombre_de_reponses"].sum()
        ]
    })

    # Générer l'histogramme avec Plotly
    return px.histogram(
        nbr_echantillons, 
        x="Diplome", 
        y="Nombre", 
        title="Nombre d'échantillons de chaque diplôme de l'année choisie",
        labels={'Diplome': 'Diplômes', 'Nombre': "Nombre d'échantillons"}
    )

# Callback pour le graphique en camembert (sunburst)
@callback(
    dash.dependencies.Output('diplome', 'figure'),
    [dash.dependencies.Input('annee_par_diplome', 'value')]
)
def get_diplome(annee_value):
    # Filtrage des données selon l'année choisie
    dut = diplome_dut[diplome_dut["Année"] == annee_value]
    lp = diplome_lp[lp["annee"] == annee_value]
    master = diplome_master[master["annee"] == annee_value]

    # Concaténation des données
    diplome = pd.concat([
        dut[['Diplôme', 'Domaine', "Nombre de réponses"]].rename(columns={"Diplôme": "Diplome"}),
        lp[['Diplôme', 'Domaine', 'Nombre de réponses']].rename(columns={"Diplôme": "Diplome"}),
        master[['diplome', 'domaine', "nombre_de_reponses"]].rename(columns={"diplome": "Diplome", "domaine": 'Domaine', "nombre_de_reponses": "Nombre de réponses"})
    ], axis=0)

    # Grouper les données par Diplome et Domaine
    diplome = diplome.groupby(by=["Diplome", "Domaine"], as_index=False)["Nombre de réponses"].sum()

    # Générer le graphique en camembert (sunburst) avec Plotly
    fig = px.sunburst(
        diplome, 
        path=["Diplome", "Domaine"], 
        values="Nombre de réponses", 
        color_continuous_scale='RdBu',
        color='Nombre de réponses', 
        title="Pourcentage des disciplines de chaque diplôme de l'année choisie"
    )
    
    return fig
