# Bilan technique des deux simulations

L’équipe des réservations pourrait tester une reconfirmation ciblée en commençant par les réservations à court délai. Le modèle identifie 152 désistements de plus que le tirage témoin sur 755 contacts simulés. Il manque toutefois près de deux cas sur trois. Une alerte ne doit jamais déclencher l’annulation automatique d’un séjour.

| Délai | Test | Alertes | Cas réels | Repérés | Fausses alertes | Manqués | Précision | Rappel |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0–60 jours | 3 659 | 755 | 959 | 345 | 410 | 614 | 45,70 % | 35,97 % |
| 61–180 jours | 6 193 | 1 265 | 2 727 | 808 | 457 | 1 919 | 63,87 % | 29,63 % |

Le score de Brier passe de 0,1942 à 0,1729 à court délai et de 0,2469 à 0,2016 à long délai. Les deux modèles améliorent la précision par rapport à leur tirage de référence. Les périodes et les taux de base diffèrent. Le second test ne permet donc pas de conclure à la supériorité de son modèle.

## Décisions à tester

1. Examiner la disponibilité des coordonnées, le statut actif et le temps restant avant l’arrivée. Exclure les rappels devenus inutiles.
2. Répartir aléatoirement les dossiers éligibles entre pratique habituelle et rappel. Regrouper les chambres d’un même groupe lorsque son identifiant existe.
3. Comparer séjours réalisés, annulations anticipées et marge nette du coût des contacts. Contrôler chaque mois le Brier, la précision et le rappel par hôtel une fois les issues connues.

Les résultats détaillés figurent dans [les exports de référence](../07_Models/Evaluation/). Ces tests rétrospectifs ne mesurent aucune perte financière évitée.
