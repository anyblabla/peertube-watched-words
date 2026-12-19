# 🛡️ Liste de mots surveillés pour PeerTube

Ce dépôt héberge une liste dynamique de mots surveillés et de grossièretés en français, formatée spécifiquement pour la fonctionnalité d'abonnement aux listes de modération de **PeerTube (version 8.3 et supérieures)**.

## 📋 Utilisation

Le dépôt principal est géré sur GitHub, et une synchronisation automatique l'envoie vers mon instance Gitea (`gitea.blablalinux.be`).

Vous pouvez vous abonner à cette liste depuis votre instance PeerTube en utilisant l'URL brute (Raw) de votre choix :

* **Via mon instance Gitea** :
  * [`https://gitea.blablalinux.be/blablalinux/peertube-watched-words/raw/branch/main/watched-words.json`](https://gitea.blablalinux.be/blablalinux/peertube-watched-words/raw/branch/main/watched-words.json)

* **Via GitHub** (le dépôt d'origine) :
  * [`https://raw.githubusercontent.com/anyblabla/peertube-watched-words/main/watched-words.json`](https://raw.githubusercontent.com/anyblabla/peertube-watched-words/main/watched-words.json)

1. Rendez-vous dans l'administration de votre instance PeerTube : **Administration > Modération > Mots surveillés > Abonnements**.
2. Cliquez sur **Ajouter un abonnement**.
3. Indiquez l'URL brute (Raw) ci-dessus.
4. Validez. La liste se synchronisera automatiquement de manière périodique.

> **Note** : Après l'ajout ou la modification de l'URL de la liste, la synchronisation avec PeerTube n'est pas instantanée. Il faut patienter un peu le temps que la tâche planifiée interne s'exécute pour que la liste soit mise à jour automatiquement.

## ⚙️ Politique d'étiquetage recommandée

Dans **Administration > Modération > Mots surveillés > Politique d'étiquetage automatique**, il est fortement conseillé d'utiliser cette liste **uniquement pour filtrer ou retenir les commentaires**, et de **ne pas activer le blocage automatique des vidéos**.

Les titres et descriptions des vidéos fédérées provenant d'instances internationales contiennent de nombreuses langues et termes techniques pouvant provoquer des faux positifs. Pour bloquer le spam de comptes ou de commentaires à la source, privilégiez en complément le plugin officiel **Akismet**.

---

> **Auteur** : ce guide est proposé par **Amaury aka BlablaLinux**. Retrouvez tous mes services sur [blablalinux.be/mes-services-publics/](https://blablalinux.be/mes-services-publics/).
