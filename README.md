# Projet-Bioinformatique---Violette-Fauck-et-Chlo-Bennasar

Notre projet en Bioinformatique consiste à créer un programme Python qui lit un fichier CSV de données de laboratoire (nombre de bactéries vivantes chez des souris traitées par antibiotique ou par placebo), et qui filtre ces données et génère automatiquement :

- 3 fichiers CSV de données filtrées, dans le dossier `output/` ;
- 3 graphiques au format PNG, dans le dossier `images/`.

# Structure du projet

```
antibio_tech.py   → script principal (à la racine)
README.md
input/            → fichier CSV d'entrée à placer ici
output/           → fichiers CSV générés (créé automatiquement)
images/           → graphiques générés (créé automatiquement)
```

# Prérequis

- Python 3
- La bibliothèque matplotlib :

```
pip install matplotlib
```

# Utilisation

1. Copier le fichier CSV dans le dossier `input/`.
2. Ouvrir un terminal à la racine du projet (là où se trouve `antibio_tech.py`).
3. Lancer le programme en donnant seulement le nom du fichier :

```
python antibio_tech.py data_real.csv
```

Sur Mac ou Linux, il peut falloir écrire `python3` au lieu de `python`.

À la fin, le message `Done: see the 'output' and 'images' folders.` s'affiche. Si on relance le programme, les anciens fichiers de `output/` et `images/` sont remplacés.

# Exécution sur Google Colab

Nous avons aussi testé le programme sur Google Colab (colab.research.google.com), qui fonctionne dans un navigateur, même sur iPad, sans rien installer. Il nous a fallu créer trois cellules dans un nouveau notebook.

Cellule 1 : importer le fichier CSV

```python
from google.colab import files
import os, shutil, sys

os.makedirs("input", exist_ok=True)
for name in files.upload():
    shutil.move(name, "input/data_real.csv")

sys.argv = ["antibio_tech.py", "data_real.csv"]
```

Une fenêtre s'ouvre pour choisir le fichier CSV, qui est copié dans `input/` sous le nom `data_real.csv`. La dernière ligne remplace la commande tapée dans un terminal : elle donne au programme le nom du fichier, sans modifier le code.

Cellule 2 : exécuter le programme

Coller tout le contenu de `antibio_tech.py` dans la cellule et l'exécuter.

Cellule 3 : afficher les graphiques

```python
from IPython.display import Image, display

for name in ["fecal", "cecal", "ileal"]:
    display(Image("images/" + name + ".png"))
```

Les graphiques obtenus sont présentés dans la partie Résultats.

# Fichier d'entrée

Le séparateur de colonnes est le point-virgule `;`. Le programme utilise ces colonnes :

- `mouse_ID` : identifiant de la souris
- `treatment` : `Antibiotic` ou `Placebo`
- `experimental_day` : jour par rapport au 21e jour de vie des souris (jour 0)
- `sample_site` : `Colon` (fèces), `Caecum` ou `Ileum`
- `counts_live_bacteria_per_wet_g` : nombre de bactéries vivantes par g

(Le nombre de souris et de jours n'est pas fixé : le programme s'adapte au fichier.)

# Fichiers générés

Données filtrées (dossier `output/`, séparateur `;`) :

- `fecal_data.csv` : échantillons `Colon`, tous les jours. Colonnes : souris, traitement, jour, comptage.
- `cecal_data.csv` : échantillons `Caecum` au jour 0. Colonnes : traitement, jour, comptage.
- `ileal_data.csv` : échantillons `Ileum` au jour 0. Colonnes : traitement, jour, comptage.

Graphiques (dossier `images/`) :

- `fecal.png` : pour chaque groupe, zone entre la valeur minimale et la valeur maximale de chaque jour, avec la moyenne en pointillés.
- `cecal.png` et `ileal.png` : un diagramme en boîte par groupe au jour 0, avec chaque échantillon affiché par un point.

Les couleurs sur les graphiques sont les mêmes partout : rouge = antibiotique, bleu = placebo.

# Résultats

graphique fécal :
<img width="2232" height="1261" alt="IMG_0213" src="https://github.com/user-attachments/assets/b1c3ee23-5487-4b80-b7f9-aa31b20f2ece" />
graphique cécal :
<img width="2310" height="1266" alt="IMG_0211" src="https://github.com/user-attachments/assets/3dc0044c-dcf8-4d3c-88db-014f9cf5b86c" />
graphique iléal :
<img width="2347" height="1264" alt="IMG_0212" src="https://github.com/user-attachments/assets/67e709c8-38f5-4d95-9bbd-393fca06f030" />

# Choix faits dans le code

- Les comptages vont d'environ 10^5 à 10^10 : ils sont tracés en log10 pour que les deux groupes restent lisibles sur le même graphique.
- Le jour 0 correspond au 21e jour de vie des souris (7e jour de traitement) : c'est le jour des prélèvements dans le caecum et l'iléon.
- La moyenne du graphique fécal est calculée sur les valeurs en log10.

# Limitations

- Le programme ne marche pas s'il est lancé sans nom de fichier, ou si le fichier n'est pas dans `input/`.
- Il doit être lancé depuis la racine du projet.
- Un comptage égal à 0 ou vide ne marche pas (le logarithme de 0 n'existe pas).
- Le séparateur `;`, les noms de colonnes et les valeurs (`Colon`, `Antibiotic`…) sont écrits dans le code, donc les majuscules, minuscules et la ponctuation doivent être repectées : `colon` ne serait pas reconnu.
- Un traitement autre que `Antibiotic` ou `Placebo` ne marche pas (aucune couleur prévue).
- Le jour 0 doit être écrit `0` dans le fichier : `0.0` ne serait pas reconnu.
- Le graphique fécal n'affiche pas une courbe par souris, seulement la zone min–max et la moyenne de chaque groupe.
- Dans les boîtes à moustaches, les valeurs extrêmes apparaissent deux fois (cercle noir de la boîte et point de l'échantillon).

# Utilisation de l'IA

Nous avons eu des difficultés pour utiliser la site permettant de tester le programme, donc nous avons utilisé une IA (Claude) pour qu’il nous explique le fonctionnement du site.

# Noms

Chloé Bennasar et Violette Fauck — BTC Préing2 G1 - groupe de projet 7
