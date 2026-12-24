# Contribuer à Atelier Power BI

Bechir, Eya et Seif utilisent chacun leur propre compte GitHub. Toute personne peut proposer une modification et demander une revue à un autre membre du groupe. Le dépôt démarre avec un projet technique déjà avancé. Lors du premier import, préciser quels fichiers existaient auparavant et conserver les dates réelles des contributions.

## Organiser le travail

- `main` conserve les versions validées pour la démonstration.
- `develop` regroupe les changements en cours de validation. Après le premier commit sur `main`, créer cette branche une seule fois avec `git switch -c develop` puis `git push -u origin develop`.
- Créer une branche courte par changement. Utiliser `feature/`, `fix/`, `docs/` ou `test/` selon le besoin.
- Décrire le résultat attendu dans une issue GitHub ou une tâche Jira. Indiquer le responsable, le livrable et les critères de validation.

## Exemple de contribution

Après avoir cloné le dépôt, partir d’une branche à jour.

```bash
git switch develop
git pull --ff-only origin develop
git switch -c docs/catalogue-kpi
```

Une fois le catalogue rédigé et vérifié, examiner les modifications avant l’envoi.

```bash
git status
git add 01_Cadrage/catalogue-kpi.md
git diff --cached
git commit -m "docs: préciser les dénominateurs des taux de désistement"
git push -u origin docs/catalogue-kpi
```

Ouvrir une pull request vers `develop`. Un autre membre reproduit le contrôle, laisse son avis et signale les écarts. Après validation, fusionner puis supprimer la branche de travail. Pour une livraison, ouvrir une pull request de `develop` vers `main` et mettre à jour [CHANGELOG.md](CHANGELOG.md) avec la date réelle de publication.

## Partager le fichier Power BI

Le PBIX est un fichier binaire. Deux modifications simultanées demanderaient une réconciliation manuelle.

1. Annoncer dans l’issue qui modifie le PBIX, sur quelle branche et pour quelles pages. Attendre la fusion de toute modification précédente du même fichier.
2. Partir du dernier PBIX validé sur `develop`. Utiliser le nom stable `05_PowerBI/Atelier Power BI.pbix`.
3. Documenter les mesures DAX ou étapes Power Query modifiées. Joindre une capture avant et après avec les mêmes filtres et les valeurs attendues.
4. Faire vérifier par un autre membre l’ouverture, les filtres, la navigation et les chiffres concernés. Libérer le fichier après fusion.
5. En cas de conflit, préserver les deux copies hors du dépôt puis reporter les changements dans une seule version et la faire tester.

## Vérifications avant la revue

- **Données** — Vérifier les droits de diffusion des fichiers, des sorties Jupyter et des données embarquées dans le PBIX. Retirer secrets, chemins personnels et informations confidentielles des éléments partagés.
- **Python** — Exécuter le notebook depuis un noyau vierge. Vérifier que les identifiants des deux tests sont distincts et présents dans History.
- **Power BI** — Sans filtre, vérifier 43 017 annulations et 1 207 non-présentations. Pour le test 0–60 jours, contrôler 345 cas détectés parmi 755 alertes.
- **Documentation** — Indiquer les contrôles effectués et ceux qui restent à faire. Reporter les contributions réelles dans le suivi Excel avec le lien de la pull request.

## Modèle de pull request

Copier les rubriques utiles dans la description.

- **Objectif** — Quel besoin ou problème motive cette modification?
- **Référence** — Quelle issue ou tâche est concernée?
- **Modifications** — Quels fichiers, mesures ou pages ont changé?
- **Validation** — Quelles étapes permettent de reproduire le contrôle ? Quels résultats étaient attendus et observés?
- **Limites** — Que reste-t-il à vérifier et par qui?