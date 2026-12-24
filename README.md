# Atelier Power BI

**Analyse et prédiction des désistements hôteliers avec Power BI et Machine Learning**

Esprit School of Business · Atelier Power BI · 2BA6  
Équipe projet — Bechir, Eya et Seif

## Quelle réservation reconfirmer en priorité ?

Si l’équipe peut contacter environ un client sur cinq chaque jour, quels dossiers doit-elle examiner en premier ? Atelier Power BI combine un diagnostic historique et un classement quotidien des réservations par risque de désistement.

Un **désistement** désigne une annulation explicite ou une non-présentation. Les 20 % représentent une capacité simulée. Le classement permet de mesurer combien de cas on aurait repérés. Seule une expérimentation avec groupe témoin permettrait de mesurer les annulations évitées.

## Lire le rapport Power BI

Depuis la page d’accueil, choisir l’un des trois tableaux de bord.

| Page | Question métier | Indicateurs principaux |
| --- | --- | --- |
| 01 · Suivi des désistements | Quel hôtel concentre les désistements et à quelle période ? | Réservations, séjours réalisés, annulations, absences, taux combiné |
| 02 · Analyse approfondie | Quels profils justifient un suivi particulier ? | Taux par délai, contribution des segments, écart entre nouveaux clients et clients récurrents |
| 03 · Risque et suivi des réservations | Quels dossiers examiner aujourd’hui ? | Rang, risque estimé, alertes, cas détectés, précision et rappel |

Les pages 01 et 02 utilisent les dates d’arrivée prévues. La page 03 utilise la date de réservation reconstituée. Ses filtres affichent des décisions déjà calculées en Python.

## Données et repères de contrôle

Le jeu **Hotel Booking Demand** contient 119 390 lignes et 32 colonnes pour City Hotel et Resort Hotel. Les arrivées prévues vont du 1er juillet 2015 au 31 août 2017. Sur l’historique complet, 43 017 annulations et 1 207 non-présentations représentent 44 224 désistements, soit **37,04 %**.

Les lignes identiques sont signalées et conservées. Sans identifiant source, plusieurs chambres d’un même groupe peuvent être indiscernables. Le champ technique `booking_id` dépend de l’ordre des lignes. Il faut donc régénérer les trois tables ensemble.

| Délai avant arrivée | Période de réservation du test | Modèle | Dossiers | Précision | Rappel |
| --- | --- | --- | ---: | ---: | ---: |
| 0 à 60 jours | Mai et juin 2017 | Boosting_7 | 3 659 | 45,70 % | 35,97 % |
| 61 à 180 jours | Janvier et février 2017 | Boosting_15 | 6 193 | 63,87 % | 29,63 % |

Les périodes et populations diffèrent. Pour le premier test, le modèle repère 345 désistements parmi 755 alertes, contre 193 pour le tirage de référence au même quota. Le quota est arrondi à l’entier supérieur chaque jour. Au-delà de 180 jours, seule l’analyse historique est disponible.

## Organisation du dépôt

Le ZIP complet contient les données et les sorties locales en plus des fichiers suivis par Git. Pour une copie clonée, suivre le [guide des données](02_Data/README.md). Consulter le [suivi des sprints](04_Scrum_Jira/README.md) et le [guide GitHub](GITHUB.md) avant la publication.

| Dossier | Contenu |
| --- | --- |
| `01_Cadrage/` | Problématique, besoins, questions décisionnelles et catalogue des KPI |
| `02_Data/` | Sources, licence, dictionnaire et diagnostic qualité |
| `03_Planning/` | Planning GanttProject, jalons et responsabilités |
| `04_Scrum_Jira/` | Backlogs, suivi Excel, revues et rétrospectives |
| `05_PowerBI/` | Rapport, mesures DAX, documentation des relations et captures |
| `06_Notebooks/` | Notebook, données locales et exports reproductibles |
| `07_Models/` | Fiches des modèles et protocole d’évaluation |
| `08_Reports/` | Rapports de sprint et rapport final |
| `09_Presentation/` | Supports de soutenance |
| `tests/` | Contrôles des données et des prédictions |

## Reproduire l’analyse

Depuis la racine du dépôt sous Windows, avec Python 3.12 et PowerShell, préparer l’environnement suivant.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe tests/test_data_quality.py
.\.venv\Scripts\python.exe 06_Notebooks/executer.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Le script exécute les cellules en ordre dans un nouveau processus IPython. Il écrit une copie illustrée dans `06_Notebooks/powerbi/main_execute.ipynb`, onze CSV dans le même dossier et deux modèles dans `07_Models/`. Les tests des exports nécessitent ces CSV. Pour le travail interactif, lancer `.\.venv\Scripts\python.exe -m jupyterlab`, puis ouvrir `06_Notebooks/main.ipynb`.

Ouvrir [le guide Power BI](05_PowerBI/README.md) avant l’actualisation. Voir le [bilan technique](08_Reports/Bilan_technique.md) pour les limites et les recommandations. Le dossier local Prive contient les documents du cours et les fichiers d’origine hors Git.

## Collaboration

L’équipe organise l’analyse selon CRISP-DM et le suivi des tâches avec Scrum, Jira, Excel et GanttProject. Les règles de revue GitHub et de modification du PBIX figurent dans [CONTRIBUTING.md](CONTRIBUTING.md). Les changements intégrés sont consignés dans [CHANGELOG.md](CHANGELOG.md).
