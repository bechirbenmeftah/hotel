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

## Organisation prévue du dépôt

Ce socle contient les fichiers de configuration et de collaboration. Ajouter les dossiers au fil de l’intégration des livrables.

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
New-Item -ItemType Directory -Force -Path 06_Notebooks/dataset, 05_PowerBI
```

1. Copier le notebook du projet dans `06_Notebooks/main.ipynb` et le rapport dans `05_PowerBI/Atelier Power BI.pbix`. Ces noms sont les conventions du dépôt.
2. Placer la copie autorisée de `hotel_bookings.csv` dans `06_Notebooks/dataset/`. Consigner l’origine et la licence dans `02_Data/` avant toute redistribution. Pour vérifier le fichier, utiliser `Get-FileHash .\06_Notebooks\dataset\hotel_bookings.csv`. L’empreinte SHA-256 attendue est `7c2ae42a7353905ea136e5c2287f17c92c5435826598bfbb8491c6f0c7b1fc06`.
3. Lancer `.\.venv\Scripts\python.exe -m jupyterlab` et ouvrir `06_Notebooks/main.ipynb`. Le dossier de travail du noyau doit être `06_Notebooks/`.
4. **Point à corriger dans le notebook initial** — La seconde définition de `score` supprime le paramètre de capacité. Conserver la première définition `score(model, part, capacity=CAPACITY)` et retirer uniquement la redéfinition à deux arguments. Redémarrer le noyau et exécuter toutes les cellules. Vérifier les cinq scénarios de capacité et les chiffres du tableau ci-dessus.
5. Dans Power BI Desktop, ouvrir le rapport et modifier les sources des requêtes `History`, `Scores` et `ScoresLong` pour viser les CSV correspondants dans `06_Notebooks/powerbi/`. Actualiser les trois tables et vérifier leurs effectifs respectifs de 119 390, 3 659 et 6 193 lignes.

Le fichier [requirements.txt](requirements.txt) cible l’environnement de vérification Python 3.12. Le notebook initial a été enregistré sous Python 3.14. Régénérer les modèles avec l’environnement choisi avant de les utiliser.

## Collaboration

L’équipe organise l’analyse selon CRISP-DM et le suivi des tâches avec Scrum, Jira, Excel et GanttProject. Les règles de revue GitHub et de modification du PBIX figurent dans [CONTRIBUTING.md](CONTRIBUTING.md). Les changements intégrés sont consignés dans [CHANGELOG.md](CHANGELOG.md).
