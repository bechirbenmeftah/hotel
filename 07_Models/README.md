# Modèles de désistement

Le notebook ajuste le prétraitement sur l’entraînement uniquement. Il exploite 17 variables, sans statut final, date du statut, tarif ni chambre attribuée. Le risque estime la probabilité d’annulation ou d’absence à partir des informations supposées disponibles à la réservation.

| Critère | 0 à 60 jours | 61 à 180 jours |
| --- | --- | --- |
| Fichier local | hotel_model.joblib | long_model.joblib |
| Estimateur | Boosting_7 | Boosting_15 |
| Entraînement | Sept. 2015 à oct. 2016, 30 608 cas | Juil. 2015 à juin 2016, 18 182 cas |
| Sélection | Brier minimum parmi sept configurations sur janvier et février 2017 | Configuration fixe, expérience distincte |
| Test | Mai et juin 2017 | Janvier et février 2017 |

Les périodes correspondent à la date de réservation reconstituée. Les intervalles entre cohortes et les contrôles de date de statut limitent les fuites temporelles. Les champs peuvent toutefois avoir changé entre l’enregistrement et l’extraction. Les groupes peuvent induire une dépendance entre observations.

Dans chaque horizon, les hôtels partagent un quota quotidien. Le classement décroissant utilise la graine 42 pour départager les égalités. On retient 20 % des dossiers de la journée, arrondis au supérieur. Les seuils de risque du premier modèle sont les quantiles 50 % et 80 % des probabilités de validation. Ils servent à la lecture des scores et ne déterminent pas le quota.

Les fichiers joblib régénérés sont locaux. Refaire l’entraînement sur une machine de confiance après tout changement de version. Ne charger aucun modèle de provenance inconnue.
