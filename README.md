# **Introduction**

Dans le cadre du module **"Python pour la Data Science"** (DSIA-4101A), nous avons eu l'opportunité de mettre en pratique les concepts de programmation en Python étudiés en cours en produisant un rapport d'étude autour d'une problématique spécifique. Ce projet, réalisé en binôme, avait pour objectif de créer un tableau de bord interactif (Dash) en se basant sur des jeux de données publics, accessibles et non modifiés.

Encadré par **Monsieur Daniel COURIVAUD**, ce projet a été développé par le binôme composé de **Diakite Ahmed** et **Bio Kouma**. Nous avons choisi de travailler sur des jeux de données relatifs à l'insertion professionnelle des diplômé.e.s, provenant de la plateforme data.gouv.fr.

Les jeux de données utilisés sont les suivants :
- **Insertion professionnelle des diplômé.e.s de Diplôme universitaire de technologie (DUT) en universités et établissements assimilés - données nationales par disciplines détaillées**  
  Source : [dataset DUT](https://www.data.gouv.fr/fr/datasets/insertion-professionnelle-des-diplome-e-s-de-diplome-universitaire-de-technologie-dut-en-universites-et-etablissements-assimiles-donnees-nationales-par-disciplines-detaillees/)

- **Insertion professionnelle des diplômé.e.s de Licence professionnelle en universités et établissements assimilés**  
  Source : [dataset Licence Pro](https://www.data.gouv.fr/fr/datasets/insertion-professionnelle-des-diplome-e-s-de-licence-professionnelle-en-universites-et-etablissements-assimiles/)

- **Insertion professionnelle des diplômés de Master en universités et établissements assimilés**  
  Source : [dataset Master](https://www.data.gouv.fr/fr/datasets/insertion-professionnelle-des-diplome-e-s-de-master-en-universites-et-etablissements-assimiles-donnees-nationales-par-disciplines-detaillees/)

### **Problématique**  
Nous avons choisi d'explorer la question suivante : **Le choix des diplômes et le domaine d'étude sont-ils déterminants pour l'insertion professionnelle ?**

---
## **Sommaire**

I. Guide utilisateur  
&nbsp;&nbsp;&nbsp;&nbsp;a. Installation et téléchargement  
&nbsp;&nbsp;&nbsp;&nbsp;b. Dashboard  

II. Guide développeur  
&nbsp;&nbsp;&nbsp;&nbsp;1. Répertoires & fichiers  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;A. images  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;B. Jeux de données  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;C. README.md  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;D. Fichiers src  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;E. main.py  

III. Prise en main de la dataset, indicateurs et analyse  
&nbsp;&nbsp;&nbsp;&nbsp;1. Nettoyage des datasets et Distribution des échantillons  
&nbsp;&nbsp;&nbsp;&nbsp;2. Statistiques par année  
&nbsp;&nbsp;&nbsp;&nbsp;3. Statistiques par domaine  
&nbsp;&nbsp;&nbsp;&nbsp;4. Statistiques par taux d'insertion  
&nbsp;&nbsp;&nbsp;&nbsp;5. Cartographies  

IV. Conclusion  


---

# I. Guide utilisateur

### A. Installation et Téléchargement

### 1. Installer Python

Pour utiliser ce projet, commencez par installer Python dans sa version 3.X.X. Python est compatible avec les systèmes Linux, macOS, et Windows. Rendez-vous sur [la page de téléchargement de Python](https://www.python.org/downloads/) et suivez les instructions pour l’installation.

Après l’installation, vérifiez que Python est bien installé en exécutant l’une des commandes suivantes dans le terminal (ou l’invite de commande sur Windows) :

```bash
$ python3 --version 
# ou
$ python --version
```

Ces commandes devraient retourner un numéro de version Python commençant par "3.X.X". Si ce n’est pas le cas, réinstallez Python en suivant les instructions sur le site officiel.

### 2. Installer pip

Pour le bon fonctionnement de ce projet, certains packages Python supplémentaires sont requis. Si votre version de Python est antérieure à 2.7.9 ou 3.4, installez pip, le gestionnaire de packages de Python. Vous trouverez les instructions pour installer pip [ici](https://pip.pypa.io/en/stable/installing/).

## B- Dashboard

Le projet est hébergé sur un dépôt Git accessible à [ce lien](lien_du_dépôt_git). Ce dépôt peut être "cloné" dans un répertoire de travail local pour être utilisé sur votre machine.

Pour démarrer le dashboard, assurez-vous d’avoir installé les packages suivants :

```python
# Bibliothèques standards
import os
import pathlib

# Bibliothèques Dash
import dash
from dash.dependencies import Input, Output, State
import dash_core_components as dcc
import dash_html_components as html
import dash_table
import dash_daq as daq

# Bibliothèques Plotly
import plotly.figure_factory as ff
import plotly.graph_objs as go
import plotly.express as px

# Bibliothèques PyData
import pandas as pd
import numpy as np
import json
import flask
```
**Installation des Packages**

Pour installer ces packages, vous pouvez utiliser l’une des commandes suivantes :

```bash
pip install package
```
# ou
```bash
python -m pip install package
```

Où package est le nom du package requis.

Une fois tous les packages installés, vous pouvez exécuter le fichier principal du projet pour lancer le dashboard en local. Le dashboard sera accessible à l'adresse suivante : http://127.0.0.1:8050/.

###  Exécution

#### . Windows
Ouvrez un terminal (Invite de commande, cmd ou PowerShell) et placez-vous dans le répertoire du projet avec la commande suivante :

```bash
# Pour CMD
CD [chemin vers le dossier]
```


```bash
#Pour PowerShell
cd [chemin vers le dossier]
```
Ensuite, pour lancer l'application, utilisez l'une des commandes suivantes :

```bash
python3 main.py
# ou
python main.py
```
#### .Linux & macOS
Ouvrez un terminal et naviguez vers le dossier du projet :

```bash
cd [chemin vers le dossier]
```

Lancez ensuite l'application avec l'une des commandes ci-dessous :

```bash
python3 main.py
# ou
python main.py
```

Après exécution, vous verrez un message indiquant que Dash est en cours d'exécution à l'adresse http://127.0.0.1:8050/.

```bash
Dash is running on http://127.0.0.1:8050/

 * Serving Flask app "app" (lazy loading)
 * Environment: production
   WARNING: This is a development server. Do not use it in a production deployment.
   Use a production WSGI server instead.
 * Debug mode: on
 ```

### UTILISATION

Une fois éxécuté, le "dashboard" est accessible à l'adresse http://127.0.0.1:8050/.

## II. Guide Développeur

### 1. Répertoires & Fichiers

Dans cette section, nous décrivons la structure du projet et le rôle de chaque répertoire et fichier.

#### A. images
Ce répertoire contient des images utilisées pour la rédaction de ce guide et l'illustration du projet.

#### B. Jeux de données
Voici les jeux de données utilisés dans le projet :

- **fr-esr-insertion_professionnelle-dut_donnees_nationales.csv** : Contient les données d'insertion professionnelle des diplômés de DUT, fournissant des statistiques nationales par disciplines détaillées.
- **fr-esr-insertion_professionnelle-lp.csv** : Fournit des informations sur l'insertion professionnelle des diplômés de Licences professionnelles dans les universités et établissements assimilés.
- **fr-esr-insertion_professionnelle-master.csv** : Contient les données d'insertion professionnelle des diplômés de Master.
- **departements.geojson** : Un fichier contenant les délimitations géographiques des départements de la France métropolitaine (source).

#### C. README.md
Le fichier Markdown principal du projet, contenant :

- Une présentation du projet avec sa problématique,
- Le guide utilisateur, avec les instructions d'installation et d'exécution,
- Ce guide développeur,
- Un rapport d'analyse.

#### E. Fichiers src
Le répertoire src est organisé pour séparer les différentes fonctionnalités de l'application. Cette structure facilite la gestion et la maintenance du code. Voici une description de chaque dossier et fichier inclus dans src :

**1. callback/**

Ce dossier contient les fonctions de callback qui contrôlent les interactions utilisateur au sein de l'application. Les callbacks permettent d'actualiser les graphiques et autres composants de manière dynamique en fonction des actions des utilisateurs, assurant une interactivité fluide.

**2. components/**

Le dossier components regroupe les éléments d'interface utilisateur réutilisables. Ce sont des modules qui peuvent être intégrés dans plusieurs pages, tels que les barres de navigation, les boutons, ou les éléments visuels communs. Cette organisation permet de réduire la redondance dans le code et d'uniformiser l'interface.

**3. pages/**

Ce répertoire est subdivisé en plusieurs fichiers représentant chacun une page de l'application. Chaque fichier contient le code de mise en page et les graphiques associés à la page concernée.

![pages](images/pages.png)

> **about.py** : Contient le code de la page "À propos", qui fournit des informations sur le projet, ses objectifs et la méthodologie adoptée.

> **distribution.py** : Ce fichier gère la page de distribution des échantillons. Il permet d'afficher des graphiques et des analyses sur la répartition des données en fonction de critères sélectionnés.

> **home.py** : Définit la page d'accueil, qui sert de point de départ pour naviguer dans le tableau de bord.

> **visualisation.py** : Gère la page principale de visualisation des données, où sont affichés les indicateurs et graphiques permettant l'exploration des statistiques par année, par discipline, et par département.



**4. utils/**

Dans notre dossier utils, nous avons regroupé des scripts auxiliaires utilisés pour préparer les données et générer les visualisations dans notre projet. Voici une brève explication de chaque fichier :

![utils](images/utils.png)

> **fabrique_all_carte.py** : Ce script est responsable de la génération des cartes interactives utilisées dans le dashboard. Il prépare les données géographiques et crée les cartes pour les différentes visualisations de l'insertion professionnelle par région ou département.

> **get_data.py** : Ce script contient les fonctions nécessaires pour charger et nettoyer les jeux de données bruts. Il permet de lire les fichiers sources, de traiter les valeurs manquantes ou spécifiques (comme "ns" ou "nd") et de transformer les données pour qu'elles soient prêtes à être utilisées dans les visualisations du dashboard.

> **transform_master.py** : Ce script est spécifiquement conçu pour transformer et préparer les données relatives aux diplômés de Master. Il applique des traitements particuliers aux données de ce niveau d'études afin de les rendre cohérentes et exploitables pour les statistiques et les graphiques du projet.

Ces scripts facilitent le traitement des données en amont, permettant ainsi au fichier principal **(main.py)** de se concentrer sur l'interface utilisateur et les éléments interactifs du dashboard.

**5. maps/**
Bien qu’il ne fasse pas directement partie de src, le dossier maps contient les fichiers nécessaires pour les visualisations géographiques dans l'application, notamment les fichiers .geojson pour les limites géographiques des départements ou régions en France. Ces fichiers sont essentiels pour afficher les cartes dans la section de cartographie de l'application.


#### E. main.py
Ce fichier constitue le cœur du projet. Il contient :

- Le code de traitement des données, permettant de charger et de nettoyer les jeux de données,
- La création de l'interface graphique de l'application,
- L'implémentation des fonctionnalités dynamiques pour rendre le tableau de bord interactif.

### 2. Le Code : main.py

Le fichier `main.py` est le point d'entrée de l'application. Il configure la structure de l'interface utilisateur, gère la navigation entre les différentes pages et lance le serveur Dash.

#### Structure Générale

Dans `main.py`, nous importons les modules nécessaires pour l'application, y compris les pages personnalisées situées dans le dossier `src.pages` (ex : `visualisation`, `home`, `about`).

```python
import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import src.pages.visualisation as visualisation
import src.pages.home as home
import src.pages.about as about
```
Configuration de l'Application

L'instance de l'application Dash est initialisée avec **app = dash.Dash(__name__, suppress_callback_exceptions=True)**. Nous activons **suppress_callback_exceptions=True** pour permettre de charger dynamiquement les composants en fonction de la page sélectionnée. Ensuite, le serveur est configuré avec **server = app.server.**

```python
app = dash.Dash(__name__, suppress_callback_exceptions=True)
server = app.server
```
**Mise en Page Principale**

L'interface principale de l'application est définie par **app.layout**. Elle comprend un composant **dcc.Location** pour gérer les URL et un **Div** pour le contenu de la page.

```python
app.layout = html.Div([
    dcc.Location(id="url", refresh=False),
    html.Div(id="page-content")
])
```
**Navigation entre les Pages**

La navigation est gérée par un callback qui met à jour le contenu de **page-content** en fonction de l'URL. Ce callback utilise pathname pour détecter l'URL et afficher la page correspondante **(/about, /home, ou /visualisation)**. Si l'URL est inconnue, la page d'accueil est affichée par défaut.

```python
@app.callback(
    Output("page-content", "children"),
    [Input("url", "pathname")]
)
def display_page(pathname):
    if pathname == "/about":
        return about.AboutPage()
    elif pathname == "/home" or pathname == "/":  # Inclure "/" comme accueil par défaut
        return home.HomePage()
    elif pathname == "/visualisation":
        return visualisation.VisuPage()  # Appel à la page de visualisation
    else:
        return home.HomePage()  # Page d'accueil par défaut
```
**Lancement du Serveur**

Pour démarrer l'application, nous utilisons la commande **app.run_server(debug=True)** dans le bloc if __name__ == "__main__":, ce qui permet de lancer le serveur en mode debug.

```python
if __name__ == "__main__":
    app.run_server(debug=True)
```
Ce mode permet de voir instantanément les modifications lors du développement de l'application.
# III. Prise en main de la dataset, indicateurs et analyse

# 1. Nettoyage des datasets et distribution des échantillons

Dans cette première étape, nous avons procédé au nettoyage des données pour éliminer les valeurs manquantes et les incohérences, en particulier les valeurs indiquées comme "ns" (non significatif) et "nd" (non disponible) dans les fichiers source. Ces valeurs ont été transformées en ***NaN*** afin de faciliter le traitement et l'analyse.

Les jeux de données utilisés couvrent différents niveaux de diplôme (DUT, Licence professionnelle, Master) et comportent chacun des colonnes indiquant des informations sur les diplômés, les disciplines, les années, et les statistiques d'insertion professionnelle. Ces données ont été standardisées pour avoir des colonnes homogènes entre les fichiers, permettant ainsi de les comparer facilement.

Une fois l'installation et l'exécution réussies, l'application s'ouvre sur la page suivante:
![Accueil](images/home.png)



Comme indiqué, pour accéder aux visualitions, faudra cliquer sur Visualisation ce qui nous dirige sur la page ci-dessous: 
![Distribution des échantillons](images/distribution.png)

***Paramètres***
La partie supérieure de la page présente les paramètres permettant d'intéragir avec les graphes. Le "slider" permet de choisir une année ou de faire défiler les années.
![Année](images/annee_filtre.png)





Dans la partie supérieure de la page, nous avons intégré un histogramme représentant le nombre d'échantillons pour chaque type de diplôme (DUT, Licence professionnelle, Master) par année. Cet histogramme permet de visualiser la répartition des échantillons au fil du temps et de constater la stabilité de la collecte de données pour chaque diplôme, avec une plus forte représentation des échantillons pour les Masters.

On constate que la proportion de ces échantillons varie peu au fil des années, avec le jeu de données sur les Masters étant le plus important, suivi par ceux sur les Licences professionnelles et les Diplômes Universitaires de Technologie (DUT).

A droite, le diagramme en camembert, quant à lui, présente les pourcentages de chaque discipline au sein de chaque diplôme, en fonction de l'année sélectionnée. Là encore, la répartition reste stable dans le temps. La discipline « Sciences, technologies et santé » représente la majorité des échantillons dans les trois jeux de données, suivie de « Droit, économie et gestion » et « Sciences humaines et sociales ». En revanche, la discipline « Lettres, langues, arts » est la moins représentée, quel que soit le type de diplôme.

### 2. Statistiques par année

Cette section permet d'explorer l'évolution de l'insertion professionnelle au fil des années. Un curseur de sélection d'année est disponible en haut de la page, offrant une vue précise pour chaque période de 2015 à 2020. En choisissant une année spécifique, les graphiques se mettent automatiquement à jour pour refléter les données correspondantes.



![stat](images/stat.png)

Les graphiques fournissent des insights sur différents indicateurs, notamment :

- **Le salaire net médian des emplois à temps plein** : Permet de visualiser l’évolution des salaires médians selon les années pour chaque type de diplôme (DUT, Licence Pro, Master). Ce paramètre est crucial pour comprendre l’attractivité des différents parcours d’études en termes de rémunération initiale.
  
- **Le taux d'emplois cadre** : Cet indicateur montre la proportion des diplômés qui obtiennent un emploi de niveau cadre, en fonction de l'année choisie.

Les utilisateurs peuvent observer comment ces statistiques évoluent au fil du temps, offrant ainsi une perspective sur les tendances dans l’insertion professionnelle.

> On constate que l'évolution de la tendance et de la distribution du taux d'emplois cadres de chaque diplôme reste stable au cours des années. En général, les diplômés en master ont plus de chance d’être recruté en tant que cadre que ceux de DUT et de licence professionnelle.

**Note :** Dans la dataset DUT, les données pour l'année 2018 ne sont pas renseignées. En conséquence, les statistiques pour cette année (2018) se concentreront principalement sur les diplômes de Licence Professionnelle (LP) et de Master.



# 3. Statistiques par domaine
Afin de permettre une analyse plus fine des données, une liste déroulante de sélection de domaine est disponible sous le curseur d'année. Les domaines disponibles sont :

![parametres](images/parametres.png)


En sélectionnant un domaine, les utilisateurs peuvent observer les performances en termes d’insertion professionnelle et de salaire pour ce secteur spécifique. Ce choix influe directement sur les données affichées dans les graphiques, permettant une comparaison rapide entre les domaines pour des indicateurs similaires.

**Ici, un emploi cadre** fait référence à un poste impliquant des responsabilités de haut niveau, souvent réservé aux diplômés ayant des compétences spécialisées. Ce type d’emploi se distingue des postes dits "non-cadres" par son niveau de qualification, les responsabilités exercées et les perspectives de carrière.

La **variation des tendances** pour les diplômés de Master et Licence Professionnelle reste relativement stable au fil des années, montrant une certaine constance dans l'insertion professionnelle pour ces niveaux d'études. En revanche, les diplômes universitaires de technologie (DUT) présentent une plus forte variabilité, avec des fluctuations un peu plus marquées.

On observe, par exemple, une **variation non négligeable en 2016 et 2017 dans le domaine du Droit, économie et gestion** pour les DUT, où le taux d'insertion et l'accès à des postes de cadre varient considérablement. Ces variations pourraient être influencées par des facteurs conjoncturels ou des changements pour les DUT dans ces années-là.

**2016**
![Cadres 2016](images/cadres_2016.png)
**2017**
![Cadres 2017](images/cadres_2017.png)

Cette analyse met en lumière la sensibilité de l'insertion professionnelle des DUT aux changements externes, comparée à la stabilité des Masters et Licences professionnelles dans les mêmes domaines.

# Salaire Net Médian par Domaine
Le salaire net médian des emplois à temps plein varie très légèrement au fil du temps. Dans cette section, nous avons filtré les statistiques sur **une période de 5 années, de 2015 à 2020**, pour observer les tendances salariales selon le type de diplôme et le domaine d'études.

Dans l’ensemble, le diplôme de Master se distingue par une augmentation notable du salaire médian au cours de cette période, tandis que les salaires des diplômés de DUT et de Licence Professionnelle restent relativement stables. En examinant plus en détail chaque discipline, nous notons les tendances suivantes :

***Droit, Économie et Gestion***

Dans cette analyse, nous avons examiné les salaires nets médians pour le domaine. Les résultats montrent une légère augmentation des salaires au fil du temps, avec des variations selon les diplômes.


| Salaire en 2015 | Salaire en 2020 |
|-----------------|-----------------|
| ![Salaire en 2015](images/droit_s_2015.png) | ![Salaire en 2020](images/droit_s_2020.png) |

Pour le diplôme **Master**, le salaire net médian des emplois à temps plein connaît une augmentation notable, passant de **1 969 € en 2015** à **2 176 € en 2020**. Cette évolution reflète une progression constante, suggérant que les diplômés de Master dans ce domaine bénéficient d’une augmentation de leur rémunération au fil du temps.

Les diplômes **DUT** et **Licence Professionnelle** montrent des évolutions plus stables, avec le DUT offrant un salaire net médian inférieur aux autres diplômes, restant en dessous de **1 500 € en 2020**. La Licence Professionnelle présente des salaires intermédiaires, entre ceux des DUT et des Masters.

**Nb** : Cette progression dans les salaires des Masters par rapport aux autres diplômes pourrait indiquer l’importance de ce niveau de qualification pour l’accès à des emplois mieux rémunérés dans ce domaine.


***Sciences humaines et sociales***

| Salaire en 2015 | Salaire en 2020 |
|-----------------|-----------------|
| ![Salaire en 2015](images/s2015.png) | ![Salaire en 2020](images/s2020.png) |

Dans le domaine des Sciences, technologies et santé, les salaires connaissent également une légère augmentation, surtout pour les diplômés de **Master** et en **Dut** ou on voit une augmentation de *200€*.


***Sciences, technologies et santé***

| Salaire en 2015 | Salaire en 2020 |
|-----------------|-----------------|
| ![Salaire en 2015](images/st_2015.png) | ![Salaire en 2020](images/st_2020.png) |

Dans ce domaine, nous observons une légère progression des salaires nets médians au fil des années, avec des augmentations variables selon les diplômes.


Pour le diplôme Master, le salaire net médian connaît une progression notable, restant au-dessus de 2 000 € tout au long de la période, ce qui reflète une valorisation significative des diplômés de niveau Master dans ce domaine. En 2020, le salaire net médian pour les titulaires d’un Master atteint un niveau élevé, consolidant ce diplôme comme une voie privilégiée vers des emplois bien rémunérés.

Les diplômés de Licence Professionnelle montrent également une progression stable, avec un salaire net médian se situant juste en dessous de celui des Masters mais supérieur aux DUT. Cette stabilité salariale met en évidence une bonne insertion pour les diplômés de Licence Pro, bien qu’à un niveau légèrement inférieur aux Masters.

Le DUT affiche une augmentation plus modeste, avec un salaire net médian qui reste inférieur à 1 700 € en 2020. Cette évolution moindre par rapport aux autres diplômes pourrait indiquer que les diplômés de DUT occupent des postes moins rémunérés ou que leur progression salariale est plus lente dans ce domaine.

> La progression salariale observée ici pour les diplômés de Master semble souligner l'importance des qualifications avancées pour accéder à des postes mieux rémunérés. La Licence Professionnelle offre un compromis avec des salaires moyens stables, tandis que le DUT semble moins valorisé sur le plan salarial. Ces différences mettent en avant l'importance des études longues dans ce domaine pour maximiser les perspectives salariales.


# 4. Statistiques par taux d'insertion

Le taux d'insertion est un indicateur essentiel pour évaluer la qualité de l'insertion des diplômés dans le monde professionnel. Cette section présente :

Le taux d'insertion général pour chaque type de diplôme, permettant de voir la proportion des diplômés qui trouvent un emploi dans les années suivant l’obtention de leur diplôme.
Le taux d'emplois cadre : offre une vue plus ciblée, en montrant la proportion des diplômés accédant directement à des postes de niveau cadre.
En utilisant les sélecteurs d’année et de domaine, les utilisateurs peuvent affiner leur analyse pour observer comment le taux d’insertion varie en fonction de ces critères, et ainsi tirer des conclusions sur l’efficacité des diplômes en matière d’insertion professionnelle.

Par exemple, ci dessous, nous sélectionnons l'année 2020, la plus récente disponible dans notre dataset afin d'offrir une vue actuelle sur les opportunités professionnelles post-études pour les différents domaines et diplômes. Ce choix permet d'analyser comment les diplômés de différentes filières se sont intégrés au marché du travail, en comparant les diplômes DUT, Licence Professionnelle, et Master LMD au sein des domaines suivants :

***Sciences humaines et sociales***

![Salaire en 2015](images/taux_s.png)

> **Observations** : Pour les DUT, le taux d'insertion médian est plus bas, avec une variation relativement faible, ce qui indique des opportunités d'emploi plus limitées pour ce diplôme dans le secteur. Les Licences Professionnelles montrent un taux d'insertion de 84-90%, avec peu de variation, reflétant des opportunités d'emploi modérées. En revanche, les Masters LMD affichent un taux d'insertion plus élevé, entre 94-97%, suggérant que le niveau de qualification supérieur favorise nettement l'employabilité dans les Sciences humaines et sociales.

***Droit, économie et gestion***

![Salaire en 2015](images/taux_droit.png)

> **Observations** :Dans ce domaine,  les DUT montrent un taux d'insertion médian légèrement plus bas, avec une variation modérée qui reflète des perspectives d'emploi moins homogènes. Les Licences Professionnelles bénéficient d'un taux d'insertion élevé, 96-100%, avec peu de variation, montrant une bonne intégration sur le marché du travail. Les Masters LMD se situent dans une fourchette de 92-98%, confirmant que les qualifications avancées dans ce domaine améliorent considérablement l'employabilité.

***Sciences, technologies et santé***

![Salaire en 2015](images/taux_st.png)

> **Observations** : Pour les DUT, le taux d'insertion médian est élevé, autour de 89-94%. Le "violin plot" montre une faible variation, ce qui suggère que la plupart des diplômés ont des opportunités d'insertion similaires et favorables. Les Licences Professionnelles affichent un taux d'insertion encore plus élevé, entre 95-100%, avec une légère variation, indiquant une forte employabilité pour ce niveau de qualification. Les Masters LMD présentent également un taux d'insertion élevé, entre 94-98%, renforçant l'idée que le niveau de spécialisation contribue positivement aux perspectives d'emploi dans ce domaine.


Dans l'ensemble, le niveau de diplôme joue un rôle significatif dans les opportunités d'insertion professionnelle. Les Masters tendent à offrir une meilleure employabilité dans les trois domaines, avec des taux d'insertion élevés et une certaine variabilité qui peut être liée à la spécialisation au sein du domaine. Les DUT et Licences Professionnelles, bien que présentant de bons taux d'insertion dans certains domaines, montrent souvent moins de variabilité, suggérant une plus grande homogénéité des débouchés pour ces diplômes. Le choix de ce type de graphique permet de visualiser clairement les distributions et les niveaux d'insertion pour chaque diplôme, offrant ainsi une comparaison directe entre les options de parcours pour les étudiants.

## 5. Cartographie

La section **Cartographie** de notre dashboard offre une représentation géographique des données d’insertion professionnelle, réparties en deux sous-onglets : **Localisation des Universités** et **Statistiques par Région**.

### Localisation des Universités
Dans cette partie, vous pouvez visualiser l'emplacement des universités et académies françaises sur une carte interactive. Deux options de visualisation sont proposées :
1. **Carte des Universités** : chaque université est marquée par un pointeur géographique sur la carte, facilitant l'identification de leur emplacement.
2. **Carte des Académies** : les académies regroupant plusieurs établissements universitaires sont localisées.

![Carte des Universités](images/loca_univ.png) 

Ce sous-onglet est utile pour comprendre la répartition géographique des institutions académiques en France et leur influence régionale. Les utilisateurs peuvent zoomer et se déplacer sur la carte pour explorer les différentes régions plus en détail.

### Statistiques par Région
Le sous-onglet **Statistiques par Région** permet d’explorer des données spécifiques liées à chaque région, en fonction de divers paramètres. Vous pouvez sélectionner le type de diplôme (DUT, Licence Professionnelle, ou Master) ainsi que le paramètre à représenter parmi :
- **Taux de Chômage** : montre la proportion de chômage par région, ce qui peut donner une idée de la santé économique régionale et son influence sur les opportunités pour les diplômés.
- **Salaire** : visualise le salaire net médian des emplois à temps plein pour les diplômés, permettant de comparer la rémunération en fonction des régions.
- **Part des Femmes** : indique la proportion de femmes diplômées employées, fournissant des informations sur l’égalité de genre dans l’insertion professionnelle régionale.

Ces cartes choroplèthes sont colorées en fonction des valeurs des paramètres sélectionnés, avec une échelle graduée pour faciliter la comparaison entre les régions.

![Carte par Taux de Chômage](images/loca_regions.png) 

Cette section est essentielle pour analyser les variations régionales des indicateurs de performance professionnelle, en offrant une vue d'ensemble des dynamiques d'emploi en France.

**Note** : Une vidéo explicative sera prochainement ajoutée pour démontrer l’utilisation de cet onglet et illustrer les différentes fonctionnalités et options d'analyse.

## 3. Conclusion

>  Pour conclure, notre étude montre qu'obtenir un diplôme de niveau Master dans les domaines « Sciences, technologies et santé » ou « Droit, économie et gestion » offre les meilleures perspectives d’insertion professionnelle en termes de stabilité et de qualité d’emploi. Ces diplômes, surtout dans des régions comme l’Île-de-France, le sud, et l’est de la France, augmentent les chances d’accéder à un emploi stable à temps plein et bien rémunéré.

En revanche, bien que les diplômes de DUT et de Licence Professionnelle offrent également de bonnes opportunités d'emploi à temps plein, il est souvent plus difficile pour leurs titulaires d'accéder à des postes de cadre ou de bénéficier de rémunérations élevées.

Le choix de la discipline s’avère aussi déterminant. Les domaines comme les « Sciences humaines et sociales » et « Lettres, langues, arts » sont généralement moins avantageux en termes de rémunération et d’accès à des postes de cadre, ce qui peut limiter les perspectives de carrière pour les diplômés de ces filières.

>  Ainsi, le niveau de diplôme, le domaine d’étude, et la région d’implantation jouent un rôle crucial dans les possibilités d’insertion professionnelle. Le choix stratégique de la filière et du niveau d’études s’avère donc essentiel pour optimiser les chances d’obtenir un emploi de qualité.











