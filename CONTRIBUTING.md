# Contribuer à peertube-watched-words

Merci de vouloir contribuer à cette liste de mots surveillés pour la modération PeerTube ! Vu la sensibilité du sujet, merci de suivre ces quelques règles.

## Comment proposer un mot ou une expression

Passez par une **issue**, pas directement par une pull request : ouvrez une nouvelle issue en utilisant le template *"Proposition de mot"*, et remplissez :

- le mot ou l'expression proposée ;
- la catégorie (grossièreté, discours de haine, harcèlement, contournement/variante orthographique, spam) ;
- un exemple de contexte réel où il a été rencontré (commentaire ou vidéo — pas besoin de lien direct si le contenu est problématique).

## Ce qui n'est pas accepté

- Une proposition sans justification ni contexte.
- Un doublon avec une entrée déjà présente dans `watched-words.json` (vérifiez avant de proposer).
- Un ajout visant à cibler une personne ou un groupe précis en dehors d'un usage de modération légitime.

## Pull requests

Les PR directes sur `watched-words.json` ne sont acceptées qu'**après validation dans une issue existante** — merci de faire référence au numéro de l'issue dans la description de la PR.

Les PR pour des améliorations techniques (structure du JSON, documentation, scripts CI, workflow) sont toujours bienvenues sans passer par cette étape.

## Format attendu

- Encodage UTF-8.
- Minuscules, sauf exception justifiée.
- Pas de doublons (vérifié automatiquement par la CI à chaque PR).
- Une entrée par élément du tableau JSON, sans espace superflu en début/fin.

## Revue et fusion

Les décisions finales (ajout, rejet, modification) reviennent au mainteneur du dépôt. Chaque issue recevra une réponse, y compris en cas de refus — avec la raison.
