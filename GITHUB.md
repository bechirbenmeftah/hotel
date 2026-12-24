# Passer du ZIP au dépôt GitHub

## Vérification locale

Extraire le dossier complet dans un nouvel emplacement. Conserver le dossier caché `.git`. Ne pas lancer `git init`. Ouvrir PowerShell dans Atelier Power BI.

```powershell
git status --short --branch
git remote -v
git branch -avv
git log --graph --all --oneline --decorate
git tag -l
git fsck --full
```

Le dépôt original utilise master et develop. Les trois commits d’origine restent accessibles sur leurs branches ou dans l’historique. Les branches integration et les tags hi-s0 à hi-s5 identifient la reprise technique. Le tag v1.0.0-rc.1 désigne une livraison technique candidate. Les commits ajoutés sont signés au nom de l’assistant dans les champs auteur et validateur, sans signature cryptographique.

## Synchronisation prudente

Avant tout envoi, vérifier le compte GitHub, le dépôt cible, la confidentialité du PBIX, les noms affichés, les droits de redistribution et l’autorisation de partager les données intégrées dans le rapport. Le dépôt doit rester privé tant que ces questions sont ouvertes. Les invitations et les demandes de fusion se vérifient directement sur GitHub.

```powershell
git fetch origin
git log --oneline --left-right origin/master...master
git branch -r
```

Si le dépôt distant a évolué, examiner les écarts avec l’équipe. Publier une nouvelle branche de revue pour éviter tout remplacement de master.

```powershell
git push origin master:refs/heads/review/atelier-power-bi-rc1
```

Ouvrir une demande de fusion de review/atelier-power-bi-rc1 vers master et solliciter Eya et Seif. Pour conserver les commits, choisir la fusion avec commit de merge. Après accord et contrôle des différences avec develop, publier les jalons et la branche de développement si nécessaire.

```powershell
git push origin develop
git push origin hi-s0 hi-s1 hi-s2 hi-s3 hi-s4 hi-s5 v1.0.0-rc.1
```

Un rejet de mise à jour exige une comparaison des branches. Ne pas forcer l’envoi. Les originaux locaux, les modèles et les sorties volumineuses sont exclus par .gitignore. Le PBIX est suivi et contient une copie des données. Les captures Git originales sont dans Prive/Preuves. Contrôler leur contenu avant partage.

## Preuves pour le chapitre GitHub

| Livrable | Élément disponible | Vérification complémentaire |
| --- | --- | --- |
| L23 | Dépôt local et adresse origin | Confirmer sur GitHub l’accès de l’enseignant et des trois membres |
| L24 | README et procédure de reproduction | Faire tester sur un second poste |
| L25 | Arborescence numérotée et documentation | Ajouter les livrables académiques manquants |
| L26 | Historique existant et commits de reprise | Distinguer les auteurs réels des contributions assistées |
| L27 | Branches, modèle de demande de fusion et protocole PBIX | Conserver les avis des relecteurs et le lien de fusion |
