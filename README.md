# Atelier Power BI

**Analyse et prédiction des annulations et des non-présentations dans deux hôtels**

Esprit School of Business, 2BA6

Bechir, Eya et Seif

## Quelles réservations reconfirmer en priorité ?

Nous avons étudié le cas d’une équipe qui peut rappeler environ un client sur cinq chaque jour. Pour choisir les dossiers à traiter en priorité, nous avons comparé deux méthodes sur les mêmes journées de réservation. La première classe les dossiers par risque de désistement. La seconde les sélectionne au hasard.

Pour les réservations effectuées en mai et juin 2017 jusqu’à 60 jours avant l’arrivée, le modèle a repéré **345 désistements sur 755 dossiers sélectionnés**, contre 193 pour le tirage au sort. Les deux méthodes disposaient du même nombre de rappels par jour.

Dans cette étude, un désistement correspond à une annulation ou à une non-présentation. Le quota de 20 % est une hypothèse de travail, arrondie au dossier supérieur chaque jour. Pour savoir combien de désistements un rappel permettrait d’éviter, il faudrait comparer les résultats avec ceux d’un groupe témoin.

## Les trois pages du rapport Power BI

1. **Suivi des désistements.** La première page présente les réservations, les séjours réalisés, les annulations et les absences. Elle permet de comparer les deux hôtels mois par mois.
2. **Analyse approfondie.** La deuxième page montre comment le taux de désistement varie selon le délai de réservation, le segment de marché et la fidélité des clients.
3. **Risque et suivi des réservations.** La dernière page présente les dossiers à reconfirmer pour la journée sélectionnée. Elle indique aussi combien de désistements le modèle a repérés et combien lui ont échappé.

Les deux premières pages utilisent la date d’arrivée prévue. La troisième utilise la date de réservation, que nous avons reconstituée en soustrayant le délai de réservation à la date d’arrivée. Les filtres affichent les rangs calculés en Python.

## Données et résultats

Le fichier **Hotel Booking Demand** regroupe 119 390 réservations et 32 variables pour City Hotel et Resort Hotel. Les arrivées prévues s’échelonnent du 1er juillet 2015 au 31 août 2017. Sur cette période, les deux hôtels ont enregistré 43 017 annulations et 1 207 non-présentations, soit **37,04 % de désistements**.

Nous avons conservé les lignes identiques, car elles peuvent correspondre à plusieurs chambres réservées par un même groupe. Le fichier source ne contient aucun identifiant unique permettant de les distinguer.

### Résultats par délai de réservation

| Délai avant arrivée | Période de réservation du test | Modèle | Dossiers | Précision | Rappel |
| - | - | - | -: | -: | -: |
| 0 à 60 jours | Mai et juin 2017 | Boosting_7 | 3 659 | 45,70 % | 35,97 % |
| 61 à 180 jours | Janvier et février 2017 | Boosting_15 | 6 193 | 63,87 % | 29,63 % |

La précision indique la part des dossiers signalés qui ont abouti à un désistement. Le rappel indique la part de tous les désistements que le modèle a repérés. Les deux tests portent sur des périodes et des groupes de clients différents. Les réservations effectuées plus de 180 jours à l’avance figurent uniquement dans l’analyse historique.

## Organisation du dépôt

Le [cadrage](01_Cadrage/README.md) présente les questions métier et le [catalogue des indicateurs](01_Cadrage/KPI_Catalogue.xlsx) détaille les calculs. Le [dictionnaire des données](02_Data/Data_Dictionary.xlsx) décrit les 32 variables. Le [diagnostic qualité](02_Data/Data_Quality.md) explique les choix de préparation.

Le [notebook](06_Notebooks/main.ipynb) contient l’analyse et l’entraînement des modèles. Le [protocole](07_Models/README.md) précise les périodes retenues pour chaque test. Le [bilan technique](08_Reports/Bilan_technique.md) présente les résultats et leurs limites.

## Reproduire l’analyse sous Windows

L’archive complète contient le CSV et les résultats locaux. Si vous avez cloné le dépôt, suivez le [guide des données](02_Data/README.md) pour placer le CSV au bon endroit.

Avec Python 3.12 installé, ouvrez PowerShell à la racine du dépôt et lancez les commandes suivantes.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe tests/test_data_quality.py
.\.venv\Scripts\python.exe 06_Notebooks/executer.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Le script enregistre le notebook exécuté et onze fichiers CSV dans `06_Notebooks/powerbi/`. Les deux modèles sont dans `07_Models/`. Pour travailler dans JupyterLab, lancez `.\.venv\Scripts\python.exe -m jupyterlab` et ouvrez `06_Notebooks/main.ipynb`.

Avant d’actualiser le rapport, consultez le [guide Power BI](05_PowerBI/README.md). Comme l’identifiant `booking_id` dépend de l’ordre des lignes, régénérez toujours les trois tables du rapport ensemble.

## Travail en équipe

Nous avons organisé l’analyse selon les phases de CRISP-DM. Le [planning](03_Planning/README.md) et le [suivi des sprints](04_Scrum_Jira/README.md) relient chaque étape aux livrables du projet.

Les [règles de contribution](CONTRIBUTING.md) expliquent comment proposer une modification et partager le fichier Power BI. Le [guide GitHub](GITHUB.md) décrit la publication du dépôt. Le [journal des modifications](CHANGELOG.md) récapitule les changements intégrés.
