# Exploitation du rapport Atelier Power BI

Le fichier [Atelier Power BI.pbix](<Atelier Power BI.pbix>) est le rapport fourni, conservé à l’identique. Les données intégrées permettent de consulter la dernière version enregistrée. Le modèle et les [25 mesures DAX](DAX_Measures.md) correspondent au [catalogue](../01_Cadrage/KPI_Catalogue.xlsx).

## Avant une démonstration

La page d’accueil mentionne Maissa Majdoub. L’équipe indiquée dans le dépôt est Bechir, Eya et Seif. Vérifier la liste officielle et les droits sur les portraits avant de mettre à jour l’accueil et les crédits. Le rapport contient également les chemins locaux d’origine.

## Actualiser les données

1. Exécuter le notebook ou utiliser les exports inclus dans le ZIP.
2. Dans Power BI Desktop, ouvrir Transformer les données puis modifier l’étape Source de History, Scores et ScoresLong. Sélectionner les CSV homonymes dans `06_Notebooks/powerbi/`. Garder la virgule comme séparateur et UTF-8 comme encodage.
3. Conserver les types du rapport pour la première comparaison. Les probabilités sont importées comme texte. La mesure Queue Risk en extrait les décimales. Si on convertit risk en nombre avec les paramètres régionaux anglais (États-Unis), adapter aussi Queue Risk pour utiliser directement la valeur numérique.
4. Fermer et appliquer les modifications, actualiser puis vérifier les cardinalités. History est reliée à chaque table de scores par booking_id en un-à-un avec filtrage bidirectionnel. Les identifiants des deux tests sont disjoints.
5. Contrôler les trois boutons d’accueil et les filtres. Sur la page 01, attendre 119 390 réservations et 37,04 % de désistements sans filtre. Sur la page 02, vérifier 46,90 % de contribution des agences en ligne. Sur la page 03, vérifier 755 et 1 265 alertes selon le délai. Les rangs sont précalculés dans chaque horizon.

Le contrôle automatisé porte sur les exports et la structure du PBIX. L’ouverture, les interactions et le rafraîchissement dans Power BI Desktop restent à valider. Une seule personne modifie le binaire à la fois. Joindre des captures avant et après aux demandes de fusion.
