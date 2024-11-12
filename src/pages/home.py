from dash import html, dcc
from src.components.navbar import Navbar  # Importer la fonction Navbar

def HomePage():
    return html.Div([
        # Titre principal
        html.H1("Insertion Professionnelle", style={'textAlign': 'center', 'fontSize': '48px', 'marginTop': '20px'}),
        
        # Barre de navigation (Navbar)
        Navbar(),  # Appel à la fonction Navbar ici
        
        # Message central
        html.Div([
            html.H2("Bienvenue sur notre dashboard interactif en temps réel", style={'textAlign': 'center', 'fontSize': '34px', 'marginTop': '60px'}),
            html.P(["Explorez les données dans la section ", 
            html.Span("Visualisation", style={'fontWeight': 'bold', 'color': '#007bff'})," et découvrez des insights interactifs !"
              ], style={'textAlign': 'center', 'fontSize': '18px', 'marginTop': '10px'}),
        ], style={'marginTop': '100px'}),

        # Logos minimalistes
        html.Div([
            html.Img(src='/assets/logo Esiee.jpg', style={'height': '50px', 'marginRight': '10px'}),
            html.Img(src='/assets/logo Ministère.jpg', style={'height': '50px', 'marginLeft': '10px'}),
        ], style={'textAlign': 'center', 'marginTop': '40px', 'marginBottom': '40px'}),
        
        # Footer avec mails
        
        html.Footer([
            html.Hr(),  # Ligne séparatrice
            html.P("Encadré par M. Courivaud", style={'textAlign': 'center', 'fontSize': '14px','marginTop': '10px'}),
            html.P("Contact : ahmed.diakite@edu.esiee.fr, bio.kouma@edu.esiee.fr", style={'textAlign': 'center', 'fontSize': '14px', 'marginTop': '5px'}),
        ], style={'position': 'relative', 'bottom': '0', 'width': '100%', 'textAlign': 'center', 'padding': '10px','backgroundColor': '#f8f8f8'})
    ], style={'height': '100vh', 'position': 'relative'})
