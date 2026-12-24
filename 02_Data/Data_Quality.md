# Atelier Power BI — Diagnostic de qualité des données

**Décision de traitement.** Conserver les 119 390 observations pour les tableaux historiques. Pour la prédiction, retenir 118 565 dossiers avant restriction du délai et des dates. La différence vient des nuitées et des occupants. Les répétitions restent dans les deux populations.

## 1. Intégrité des résultats

Le rapprochement de `reservation_status` et de `is_canceled` ne révèle aucune contradiction dans le fichier de référence.

| Statut final | Cible | Dossiers | Part |
| --- | ---: | ---: | ---: |
| Check-Out | 0 | 75 166 | 62,96 % |
| Canceled | 1 | 43 017 | 36,03 % |
| No-Show | 1 | 1 207 | 1,01 % |

Les 44 224 désistements représentent **37,04 %** des dossiers. Le taux d’annulation stricte exclut les 1 207 absences. Employer le taux combiné pour mesurer la cible des modèles. Écarter le statut final et sa date des prédicteurs.

## 2. Complétude

Les taux sont calculés sur les 119 390 lignes, champ par champ. Une même ligne peut avoir plusieurs champs absents.

| Champ | Absences | Taux | Décision |
| --- | ---: | ---: | --- |
| company | 112 593 | 94,31 % | Conserver le code absent. Le client peut ne pas avoir de société associée. |
| agent | 16 340 | 13,69 % | Conserver le code absent sans en déduire automatiquement une vente directe. |
| country | 488 | 0,41 % | Isoler les origines inconnues dans toute ventilation géographique. |
| children | 4 | 0,003 % | Garder le total des occupants inconnu. Dans le pipeline, apprendre la médiane sur l’entraînement uniquement. |

La suppression de toutes les lignes incomplètes ne laisserait que **217 dossiers**. Les champs administratifs expliquent une grande partie de ces absences. Ils ne figurent pas parmi les prédicteurs.

Le texte `Undefined` est une modalité enregistrée pour 1 169 repas, 2 segments et 5 canaux. La conserver séparément des valeurs `NULL` et `NA`. Les deux dossiers du segment indéfini se sont désistés. Leur effectif ne permet pas de classer ce segment comme prioritaire.

## 3. Répétitions et sensibilité du taux

La comparaison porte sur les 32 colonnes avant création de `booking_id`. La première occurrence de chaque combinaison sert de référence.

| Périmètre | Lignes | Désistements | Taux |
| --- | ---: | ---: | ---: |
| Historique complet | 119 390 | 44 224 | 37,04 % |
| Combinaisons distinctes uniquement | 87 396 | 24 025 | 27,49 % |

Supprimer les 31 994 répétitions ferait baisser le taux de **9,55 points**. Parmi ces répétitions, 20 199 correspondent à des désistements. Sans identifiant source, impossible de distinguer systématiquement une erreur de saisie d’une réservation de plusieurs chambres. Conserver le drapeau `repeat_row` et demander une référence de groupe avant toute déduplication.

## 4. Périmètre de la prédiction

| Contrôle | Lignes | Traitement |
| --- | ---: | --- |
| Adultes + enfants + bébés égal à zéro | 180 | Exclure du modèle. Une valeur inconnue reste distincte de zéro. |
| Nuits en semaine + nuits le week-end égales à zéro | 715 | Exclure du modèle de séjour avec nuitée. Examiner un éventuel usage de jour. |
| Deux conditions réunies | 70 | Compter ces lignes une seule fois. |
| Statut antérieur à la réservation reconstituée | 0 | Exclure si ce cas apparaît lors d’une mise à jour. |

Les exclusions distinctes représentent 180 + 715 − 70 = **825 lignes**. Parmi les 118 565 dossiers restants, 54 990 ont un délai de 0 à 60 jours, 38 925 un délai de 61 à 180 jours et 24 650 dépassent 180 jours. Cette dernière tranche contribue aux analyses descriptives uniquement. Les fenêtres temporelles du notebook réduisent ensuite les effectifs de test.

## 5. Tarifs et dates

- **Tarifs.** Le tarif journalier moyen varie de −6,38 à 5 400. Le seuil du centile 99,9 vaut environ 326,20. Le notebook signale 120 tarifs strictement au-dessus de ce seuil et un tarif négatif. Les 1 959 tarifs nuls méritent un examen séparé. Aucun de ces contrôles ne justifie à lui seul une suppression. Le modèle exclut le tarif.
- **Dates.** Les 119 390 dates d’arrivée se reconstruisent à partir de l’année, du mois anglais et du jour. En soustrayant le délai, on obtient une estimation du jour de réservation. Comparer les mêmes mois entre années puisque 2015 et 2017 sont incomplètes.
- **Temporalité.** Certaines informations peuvent avoir changé après la réservation. Avant un usage opérationnel, comparer les champs retenus à une copie datée de l’enregistrement initial.

## 6. Validation avant diffusion

1. Exécuter les [tests de référence](../tests/test_data_quality.py) selon le [guide](README.md). Les anomalies attendues sont comptées pour détecter une dérive.
2. Avant de relancer le notebook, conserver la définition de `score` qui accepte le paramètre de capacité. La seconde définition de la version initiale bloque l’analyse de sensibilité.
3. Vérifier l’unicité des identifiants dans chaque export, leur présence dans History et l’absence de chevauchement entre les deux tests. Dans Power BI, contrôler la conversion de `risk` importé comme texte sur quelques dossiers des deux horizons.
4. Rapprocher les totaux des feuilles Historique et Ciblage du [catalogue](../01_Cadrage/KPI_Catalogue.xlsx). Le premier test repère 345 cas sur 755 alertes. La conclusion rédigée dans le notebook initial mentionne encore 331 cas. Les résultats recalculés et la matrice de confusion donnent 345.

Ces vérifications portent sur la cohérence des données et des résultats historiques. Pour estimer l’effet des rappels sur les séjours réalisés, il faudrait comparer les clients contactés à un groupe témoin.