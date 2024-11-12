from dash import html
from src.components.header import Header
from src.components.footer import Footer

def AboutPage():
    return html.Div(
        children=[
            Header(),
            html.Div("À propos de ce tableau de bord", className="content"),
            Footer()
        ],
        className="about-page"
    )
