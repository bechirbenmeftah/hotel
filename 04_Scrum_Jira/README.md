# Correspondance entre sprints, CRISP-DM et Git

Le cahier des charges mentionne un cadrage S0. Le fichier « Sprint Projet.txt » détaille cinq sprints numérotés de 1 à 5. Cette répartition documente la reprise du travail préexistant. Les jalons Git datent de l’intégration locale. Ils ne prouvent aucune réunion ni validation antérieure.

| Étape | Phase dominante | Incrément à examiner | Branche |
| --- | --- | --- | --- |
| S0 | Compréhension métier | [Questions et critères](../01_Cadrage/README.md) | integration/s0-cadrage |
| S1 | Compréhension métier et données | [Dictionnaire](../02_Data/Data_Dictionary.xlsx), [catalogue](../01_Cadrage/KPI_Catalogue.xlsx) et contrôles | integration/s1-donnees |
| S2 | Préparation | [Journal des transformations](../02_Data/Transformations.csv), dates et populations | integration/s2-preparation |
| S3 | Modélisation | [Notebook](../06_Notebooks/main.ipynb) et [protocole](../07_Models/README.md) | integration/s3-modeles |
| S4 | Évaluation | [Bilan](../08_Reports/Bilan_technique.md) et [tests](../tests/test_exports.py) | integration/s4-evaluation |
| S5 | Déploiement | [Rapport Power BI](../05_PowerBI/README.md) et guide de reproduction | integration/s5-powerbi |

## Pièces à collecter

Pour chaque sprint, joindre le backlog retenu, les retours et décisions de revue, la rétrospective, le burndown et la vélocité réels. Ajouter le Product Backlog initial et les comptes rendus quotidiens demandés pour les sprints 2 à 5. Relever les rotations de rôles effectives avec les membres du groupe. Les formulaires du cours dans Prive/Documents sont des modèles vierges.

## Critères de fin

- Le livrable est identifiable, versionné et reproductible.
- Une autre personne de l’équipe a vérifié le résultat et consigné son avis.
- Les hypothèses, limites et résultats sont documentés.
- La démonstration est réalisable et la tâche Jira reflète l’état réel du travail.
