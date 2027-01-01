# PARC-1 · Je coupe un câble : le parc reste ouvert ?

| Parcours | Niveau | Notions | Plateforme | Durée |
|---|---|---|---|---|
| TP Packet Tracer | Débutant à CCNA | Redondance, OSPF, HSRP, VLAN | Cisco Packet Tracer 9.2 | 15 min |

Le lab de la vidéo **« 1 câble coupé : le parc d'attractions ferme ? »**. Tout est déjà configuré : 70 appareils, 89 câbles, 12 réseaux. Tu observes, tu coupes, tu comprends.

**[Télécharger le fichier Packet Tracer (.pkt)](topology/PARC-1.pkt)**

Il a été enregistré avec Packet Tracer 9.2 : une version plus ancienne peut refuser de l'ouvrir.

**Ta mission :** la caisse doit toujours joindre le serveur des billets, même quand un câble lâche. Vérifie si ce réseau tient, et trouve où il ne tient pas.

## La topologie

![Le parc d'attractions](diagrams/topology.png)

| Quartier | Réseaux (VLAN) |
|---|---|
| L'entrée | Billetterie 10, Boutiques 20, Visiteurs 30 |
| Les manèges | Grand huit 40, Grande roue 50, Caméras 60 |
| L'hôtel | Réception 110, Chambres 120, Restaurant 130 |
| Les coulisses | Bureaux 140, Spectacle 150, Serveurs 160 |

Le troisième nombre de l'adresse est le numéro du VLAN : le VLAN 40 utilise `10.0.40.0/24`. La passerelle des postes se termine toujours par `.1`.

| Appareil | Rôle |
|---|---|
| Caisse-1 | Le poste qui vend les billets |
| SRV-BILLETS | Le serveur des billets, `10.0.160.11` |
| DSW1 à DSW4 | Les switchs de distribution, qui savent aussi router |
| R1 à R4 | Les routeurs du cœur |
| SITE-WEB | Internet simulé, `198.51.100.10` |

## 1. Ouvrir et attendre
Ouvre le fichier et attends environ 2 minutes. Les voyants orange passent au vert : le STP (Spanning Tree Protocol) vérifie qu'il n'y a pas de boucle.

## 2. Vérifier que tout marche
Sur **Caisse-1**, ouvre Desktop > Command Prompt :

```text
ping 10.0.160.11
ping 198.51.100.10
```

Les deux répondent. Une ou deux réponses peuvent manquer la première fois : les machines se cherchent encore.

Dans Desktop > **Web Browser**, ouvre `http://billets.parc.mtc` : la page du serveur s'affiche.

Sur **Borne-1**, un poste de visiteur, lance les deux mêmes pings. Lequel est refusé, et pourquoi ?

## 3. Noter le chemin
Sur **Caisse-1** :

```text
tracert 10.0.160.11
```

Note la deuxième adresse : c'est le routeur emprunté. Packet Tracer peut afficher un temps absurde sur la première ligne. N'en tiens pas compte.

## 4. Couper
1. Sur **Caisse-1**, lance `ping -n 100 10.0.160.11` et attends 5 réponses.
2. Avec l'outil **Delete**, supprime le câble entre **DSW1** et **R1**.
3. Ne touche plus à rien pendant 30 secondes. Combien de réponses se perdent ?
4. Arrête avec **Ctrl+C**, puis relance `tracert 10.0.160.11`. Qu'est-ce qui a changé ?

??? success "Ce que tu dois voir"
    Quelques réponses se perdent, puis le ping repart sans que personne ne touche à rien. Dans notre lab, 3 réponses sur 59 ont manqué.

    Avant la coupure, la deuxième adresse est `10.255.0.1` : c'est **R1**. Après, c'est `10.255.0.9` : c'est **R2**.

    **OSPF** (Open Shortest Path First) est un protocole de routage parmi d'autres. DSW1 et les routeurs se préviennent entre eux et calculent un autre chemin.

    Un deuxième chemin déjà prêt, c'est la **redondance**.

??? success "Pourquoi Borne-1 n'atteint pas le serveur"
    C'est voulu. La liste de filtrage `VISITEURS` laisse les visiteurs aller sur Internet, mais pas dans le réseau du parc.

## 5. Trouver la limite
Supprime maintenant le câble entre **Caisse-1** et **SW-BILLETS**, puis relance le ping.

??? success "Ce que tu dois voir"
    Plus aucune réponse, et rien ne revient : la caisse n'a qu'un seul câble. La redondance protège seulement là où un deuxième chemin existe. Une entreprise la met donc là où une panne coûte cher.

## Recommencer
Ferme le fichier **sans enregistrer**, puis rouvre-le : le parc est de nouveau complet.

!!! note "Ce qui est simulé"
    Le parc, ses adresses et son site web sont fictifs. Les bornes Wi-Fi sont câblées, mais leur réseau sans fil n'est pas configuré.
