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

Cette copie autonome porte le nom Atelier Power BI. Les messages et les fichiers historiques reprennent ce nom. Les identifiants des commits ont donc changé. Les branches locales, les relations entre commits, les dates et les auteurs ont été conservés. Les références hi-s0 à hi-s5 correspondent aux étapes d’intégration technique. Le tag v1.0.0-rc.1 désigne la version candidate.

## Utilisation avec GitHub

Cette copie ne définit aucun dépôt distant. Pour conserver l’historique d’un dépôt GitHub déjà partagé, reprendre les fichiers modifiés dans une branche de son clone habituel, sans copier le dossier .git. Vérifier les suppressions et les nouveaux noms de fichiers, puis ouvrir une demande de fusion. Les anciens commits du dépôt distant garderont leur contenu. Éviter tout envoi forcé.

Pour publier séparément cette copie et son historique renommé, utiliser un nouveau dépôt privé vide. Vérifier d’abord les droits de diffusion des données du PBIX et les noms affichés sur sa page d’accueil. Les fichiers privés et les modèles locaux restent exclus par .gitignore. Les invitations et validations se contrôlent dans GitHub.

## Preuves pour le chapitre GitHub

| Livrable | Élément disponible | Vérification complémentaire |
| --- | --- | --- |
| L23 | Dépôt local | Confirmer sur GitHub l’accès de l’enseignant et des trois membres |
| L24 | README et procédure de reproduction | Faire tester sur un second poste |
| L25 | Arborescence numérotée et documentation | Ajouter les livrables académiques manquants |
| L26 | Historique existant et commits de reprise | Distinguer les auteurs réels des contributions assistées |
| L27 | Branches, modèle de demande de fusion et protocole PBIX | Conserver les avis des relecteurs et le lien de fusion |
