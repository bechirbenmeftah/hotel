# Atelier Power BI — Données de réservation

**Atelier Power BI, ESB, 2BA6**  
Bechir, Eya et Seif

Le responsable des réservations peut-il mieux cibler les dossiers à reconfirmer s’il peut contacter environ un client sur cinq par jour ? L’analyse porte sur les annulations et les non-présentations de deux hôtels. Le quota est une hypothèse de simulation.

## Inventaire des sources

| Élément | Description |
| --- | --- |
| Jeu de données | Hotel Booking Demand, copie de travail de l’équipe issue de Kaggle |
| Fichier de référence | `hotel_bookings.csv`, texte UTF-8 séparé par des virgules, première ligne d’en-tête |
| Granularité | Une ligne par enregistrement de réservation. Plusieurs chambres peuvent partager les mêmes caractéristiques. |
| Volume | 119 390 lignes et 32 colonnes, dont 79 330 lignes City Hotel et 40 060 Resort Hotel |
| Arrivées prévues | Du 1er juillet 2015 au 31 août 2017. Seule 2016 couvre une année entière. |
| Fréquence | Extrait historique fixe. Aucune alimentation automatique configurée. |
| Clé | Aucune clé métier fournie. Le notebook numérote les lignes à partir de 1 dans leur ordre d’origine. |
| Diffusion | La page Kaggle exacte, le déposant et la licence de cette copie restent à confirmer avant redistribution. Le rapport PBIX incorpore des données. |

Empreinte SHA-256 de la copie analysée

```text
7c2ae42a7353905ea136e5c2287f17c92c5435826598bfbb8491c6f0c7b1fc06
```

## Documentation et contrôles

| Ressource | Utilisation |
| --- | --- |
| [Dictionnaire des données](Data_Dictionary.xlsx) | Consulter les types métier, les exemples et les règles des 32 champs. Filtrer la feuille Profil sur les absences. |
| [Diagnostic qualité](Data_Quality.md) | Vérifier les constats, les limites et le passage de l’historique à la population éligible. |
| [Catalogue des indicateurs](../01_Cadrage/KPI_Catalogue.xlsx) | Retrouver les définitions et les expressions DAX, puis contrôler les résultats par population et par horizon. |
| [Tests Python](../tests/test_data_quality.py) | Reproduire les contrôles sur le CSV brut, indépendamment du notebook et de Power BI. |

## Lancer les tests

Depuis la racine du dépôt avec Python 3.12 et pandas, placer la copie locale dans `06_Notebooks/dataset/hotel_bookings.csv`. Le fichier brut reste hors du dépôt.

```powershell
python -m unittest discover -s tests -p "test_data_quality.py" -v
```

Pour utiliser un autre emplacement, définir la variable dans la session PowerShell avant le lancement.

```powershell
$env:HOTEL_CSV = "C:\Donnees\hotel_bookings.csv"
python tests/test_data_quality.py
Remove-Item Env:HOTEL_CSV
```

Les 12 tests comparent le fichier à cette version précise. En cas d’écart, vérifier d’abord la provenance, le séparateur et les marqueurs de valeurs manquantes. Une nouvelle extraction légitime nécessite une revue des références et des deux classeurs. Les tests ne recalculent pas les prédictions.

## Du CSV aux tableaux de bord

Le notebook produit les trois tables à partir du même ordre de lignes. Une modification du tri peut changer les identifiants techniques. Régénérer les trois exports ensemble dans `06_Notebooks/powerbi/` avant d’actualiser le rapport.

| Table | Lignes | Population et date de référence |
| --- | ---: | --- |
| History | 119 390 | Toutes les réservations, ventilées selon l’arrivée prévue |
| Scores | 3 659 | Délai de 0 à 60 jours, réservations de mai et juin 2017 |
| ScoresLong | 6 193 | Délai de 61 à 180 jours, réservations de janvier et février 2017 |

Chaque table de scores rejoint History par `booking_id`. Les deux tests couvrent des périodes distinctes. Le rang et la décision de contact sont calculés en Python avant application des filtres du rapport.